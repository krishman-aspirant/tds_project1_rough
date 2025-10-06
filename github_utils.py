import requests
import base64

API_URL = "https://api.github.com"

def get_github_username(token: str) -> str:
    """Gets the GitHub username for the authenticated user."""
    headers = {"Authorization": f"token {token}"}
    response = requests.get(f"{API_URL}/user", headers=headers)
    response.raise_for_status()
    return response.json()["login"]

def create_github_repo(repo_name: str, token: str) -> str:
    """Creates a public GitHub repository."""
    print(f"Creating GitHub repo: {repo_name}")
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }
    data = {
        "name": repo_name,
        "private": False,
        "auto_init": True,
    }
    response = requests.post(f"{API_URL}/user/repos", headers=headers, json=data)
    if response.status_code == 422:  # Repo already exists
        print(f"Repo {repo_name} already exists.")
        username = get_github_username(token)
        return f"https://github.com/{username}/{repo_name}"
    response.raise_for_status()
    return response.json()["html_url"]

def upload_file_to_repo(owner: str, repo_name: str, token: str, file_path: str, file_content: str, is_base64: bool = False) -> str:
    """
    Uploads a file to the specified GitHub repository.
    Returns the commit SHA.
    """
    print(f"Uploading {file_path} to {repo_name}")
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }
    url = f"{API_URL}/repos/{owner}/{repo_name}/contents/{file_path}"

    if is_base64:
        content_encoded = file_content
    else:
        content_encoded = base64.b64encode(file_content.encode('utf-8')).decode('utf-8')

    data = {
        "message": f"feat: Add {file_path}",
        "content": content_encoded,
    }

    response = requests.put(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()["commit"]["sha"]

def enable_github_pages(owner: str, repo_name: str, token: str) -> str:
    """Enables GitHub Pages for the repository."""
    print(f"Enabling GitHub Pages for {repo_name}")
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }
    data = {"source": {"branch": "main", "path": "/"}}
    url = f"{API_URL}/repos/{owner}/{repo_name}/pages"

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 409: # Already enabled
        print("GitHub Pages is already enabled.")
        return response.json().get("html_url", f"https://{owner}.github.io/{repo_name}/")

    response.raise_for_status()

    pages_url = response.json()["html_url"]
    print(f"GitHub Pages enabled at {pages_url}")
    return pages_url
