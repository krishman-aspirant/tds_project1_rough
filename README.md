# Automated App Builder

This project is an application that automates the building, deployment, and updating of web applications based on a given brief. It is designed to receive a JSON request, generate an application, deploy it to GitHub Pages, and notify an evaluation server.

## Features

- **API Endpoint**: A FastAPI endpoint to receive task requests.
- **Dynamic App Generation**: Generates a web application based on the provided brief (currently a placeholder).
- **GitHub Integration**: Creates a GitHub repository, uploads the generated app, and enables GitHub Pages (currently placeholders).
- **Evaluation Notification**: Notifies an external evaluation server upon successful deployment, with a retry mechanism.
- **Configuration Management**: Uses a `.env` file to manage secrets and configuration.

## Project Structure

```
.
├── .env                  # Environment variables (SECRET, GITHUB_TOKEN)
├── .gitignore            # Files to be ignored by Git
├── config.py             # Configuration loader using pydantic-settings
├── generator.py          # App generation logic
├── github_utils.py       # GitHub API interaction utilities
├── main.py               # Main FastAPI application
├── notifier.py           # Evaluation server notification logic
├── README.md             # This file
└── requirements.txt      # Python dependencies
```

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure your environment:**
    -   Create a `.env` file in the root directory by copying the example:
        ```bash
        cp .env.example .env
        ```
    -   Update the `.env` file with your actual `SECRET` and `GITHUB_TOKEN`.
        ```
        SECRET="your-shared-secret"
        GITHUB_TOKEN="your-github-personal-access-token"
        ```

## Usage

1.  **Run the application:**
    ```bash
    uvicorn main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.

2.  **Send a task request:**
    You can send a POST request to the `/api-endpoint` with a JSON payload like the one below. A tool like `curl` or Postman can be used.

    ```bash
    curl -X POST "http://127.0.0.1:8000/api-endpoint" \
    -H "Content-Type: application/json" \
    -d '{
      "email": "student@example.com",
      "secret": "your-shared-secret",
      "task": "captcha-solver-xyz",
      "round": 1,
      "nonce": "ab12-...",
      "brief": "Create a captcha solver.",
      "checks": ["Repo has MIT license"],
      "evaluation_url": "https://example.com/notify",
      "attachments": []
    }'
    ```

    The application will then process the request in the background. Check the console output to see the processing steps.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.