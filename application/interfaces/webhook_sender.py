from typing import Protocol


class WebhookSender(Protocol):
    async def send(self, url: str, payload: dict) -> None:
        ...
