from temporalio.client import Client
from temporalio.worker import Worker

from src.activities import say_hello, process_request, reject_request
from src.workflows import HelloWorkflow, ApprovalWorkflow


async def main():
    client = await Client.connect("localhost:7233")

    worker = Worker(
        client,
        task_queue="hello-task-queue",
        workflows=[HelloWorkflow, ApprovalWorkflow],
        activities=[say_hello, process_request, reject_request],
    )

    print("Worker started. Listening on 'hello-task-queue'...")
    await worker.run()


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
