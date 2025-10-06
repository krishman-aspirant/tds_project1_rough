import time
import requests

def notify_evaluation_server(evaluation_url: str, payload: dict):
    """
    Sends a POST request to the evaluation server with a JSON payload.
    Implements a simple retry mechanism with exponential backoff.
    """
    max_retries = 5
    delay = 1  # initial delay in seconds

    for attempt in range(max_retries):
        try:
            response = requests.post(evaluation_url, json=payload, timeout=10)
            if response.status_code == 200:
                print(f"Successfully notified evaluation server at {evaluation_url}")
                return
            else:
                print(f"Attempt {attempt + 1}/{max_retries}: Failed to notify server. Status code: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt + 1}/{max_retries}: An error occurred: {e}")

        if attempt < max_retries - 1:
            print(f"Retrying in {delay} seconds...")
            time.sleep(delay)
            delay *= 2  # Exponential backoff

    print("Failed to notify evaluation server after all retries.")