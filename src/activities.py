from temporalio import activity


@activity.defn
async def say_hello(name: str) -> str:
    print(f"Running activity for {name}")
    return f"Hello, {name}!"


@activity.defn
async def process_request(requester: str) -> str:
    print(f"[APPROVED] Processing request from {requester}")
    return f"Request from {requester} has been approved and processed!"


@activity.defn
async def reject_request(requester: str) -> str:
    print(f"[REJECTED] Rejecting request from {requester}")
    return f"Request from {requester} has been rejected."
