from datetime import datetime
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type


class HttpWebhookSender:
    @retry(
        stop=stop_after_attempt(3), 
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type(Exception),
        reraise=True,
    )
    async def send(self, url: str, payload: dict):
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.post(url, json=payload)

            if response.status_code >= 400:
                raise Exception(f"Webhook failed: {response.status_code}")
