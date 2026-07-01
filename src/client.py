from temporalio.client import Client

from src.workflows import ApprovalWorkflow


async def main():
    client = await Client.connect("localhost:7233")

    # Start the approval workflow — it will sit "Running" until you signal it
    handle = await client.start_workflow(
        ApprovalWorkflow.run,
        "Kavish",
        id="approval-workflow-1",
        task_queue="hello-task-queue",
    )

    print(f"Workflow started! ID: {handle.id}")
    print("Go to http://localhost:8233 to see it running.")
    print("Then send a signal from the UI or run one of:")
    print("  temporal workflow signal --workflow-id approval-workflow-1 --name approve")
    print("  temporal workflow signal --workflow-id approval-workflow-1 --name reject")
    print()
    print("Waiting for workflow to complete...")
    result = await handle.result()
    print(f"Result: {result}")


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
