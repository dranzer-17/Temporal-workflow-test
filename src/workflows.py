from datetime import timedelta

from temporalio import workflow

with workflow.unsafe.imports_passed_through():
    from src.activities import say_hello, process_request, reject_request


@workflow.defn
class HelloWorkflow:
    @workflow.run
    async def run(self, name: str) -> str:
        return await workflow.execute_activity(
            say_hello,
            name,
            start_to_close_timeout=timedelta(seconds=10),
        )


@workflow.defn
class ApprovalWorkflow:
    def __init__(self):
        self._approved: bool | None = None  # None = pending, True = approved, False = rejected

    @workflow.signal
    async def approve(self):
        workflow.logger.info("Signal received: APPROVED")
        self._approved = True

    @workflow.signal
    async def reject(self):
        workflow.logger.info("Signal received: REJECTED")
        self._approved = False

    @workflow.run
    async def run(self, requester: str) -> str:
        workflow.logger.info(f"Approval workflow started for: {requester}. Waiting for signal...")

        # Block here until approve() or reject() signal arrives (timeout after 1 hour)
        await workflow.wait_condition(
            lambda: self._approved is not None,
            timeout=timedelta(hours=1),
        )

        if self._approved:
            return await workflow.execute_activity(
                process_request,
                requester,
                start_to_close_timeout=timedelta(seconds=10),
            )
        else:
            return await workflow.execute_activity(
                reject_request,
                requester,
                start_to_close_timeout=timedelta(seconds=10),
            )
