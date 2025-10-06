import asyncio
import base64
from typing import List, Optional

from fastapi import FastAPI, BackgroundTasks, HTTPException
from pydantic import BaseModel, HttpUrl

import generator
import github_utils
import notifier
from config import settings

# Pydantic models for request and response
class Attachment(BaseModel):
    name: str
    url: str  # data URI

class TaskRequest(BaseModel):
    email: str
    secret: str
    task: str
    round: int
    nonce: str
    brief: str
    checks: List[str]
    evaluation_url: HttpUrl
    attachments: Optional[List[Attachment]] = None

app = FastAPI()

async def process_task(request: TaskRequest):
    """
    This function is run in the background to process the task.
    It generates the app, creates a GitHub repo, and notifies the evaluation URL.
    """
    print(f"Processing task: {request.task}")
    try:
        # 1. Get GitHub username
        owner = github_utils.get_github_username(settings.GITHUB_TOKEN)
        repo_name = f"task-{request.task}"

        # 2. Create GitHub repo
        repo_url = github_utils.create_github_repo(repo_name, settings.GITHUB_TOKEN)

        # 3. Generate application files
        app_code = generator.generate_app(request.brief)
        readme_content = f"# {request.task}\n\n{request.brief}"
        license_content = "MIT License\n\n[...]" # A real implementation would have the full license text

        # 4. Upload files to repo
        commit_sha = github_utils.upload_file_to_repo(owner, repo_name, settings.GITHUB_TOKEN, "index.html", app_code)
        github_utils.upload_file_to_repo(owner, repo_name, settings.GITHUB_TOKEN, "README.md", readme_content)
        github_utils.upload_file_to_repo(owner, repo_name, settings.GITHUB_TOKEN, "LICENSE", license_content)

        if request.attachments:
            for attachment in request.attachments:
                # Decode base64 data URI
                # format: data:[<mediatype>][;base64],<data>
                header, encoded = attachment.url.split(",", 1)
                is_base64 = ";base64" in header
                if is_base64:
                    github_utils.upload_file_to_repo(
                        owner, repo_name, settings.GITHUB_TOKEN, attachment.name, encoded, is_base64=True
                    )

        # 5. Enable GitHub Pages
        pages_url = github_utils.enable_github_pages(owner, repo_name, settings.GITHUB_TOKEN)

        # 6. Notify the evaluation server
        notification_payload = {
            "email": request.email,
            "task": request.task,
            "round": request.round,
            "nonce": request.nonce,
            "repo_url": repo_url,
            "commit_sha": commit_sha,
            "pages_url": pages_url,
        }
        notifier.notify_evaluation_server(str(request.evaluation_url), notification_payload)

        print(f"Finished processing task: {request.task}")

    except Exception as e:
        print(f"An error occurred during task processing: {e}")

@app.post("/api-endpoint")
async def receive_task(request: TaskRequest, background_tasks: BackgroundTasks):
    """
    Receives a task request, verifies the secret, and starts a background task.
    """
    if request.secret != settings.SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret")

    background_tasks.add_task(process_task, request)
    return {"message": "Task received and is being processed."}

@app.get("/")
def read_root():
    return {"message": "API is running. Use the /api-endpoint to post tasks."}