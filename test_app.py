import asyncio
from main import process_task, TaskRequest

async def main():
    """
    Runs the task processing logic directly for testing purposes.
    """
    test_request = TaskRequest(
        email="student@example.com",
        secret="test-secret",
        task="test-task-123",
        round=1,
        nonce="xyz-789",
        brief="Create a simple test page.",
        checks=["Check for title"],
        evaluation_url="http://localhost:9000/notify",
        attachments=[]
    )

    print("--- Starting test ---")
    await process_task(test_request)
    print("--- Test finished ---")

if __name__ == "__main__":
    asyncio.run(main())