from faststream.rabbit import RabbitBroker


class RabbitPublisher:
    def __init__(self, broker: RabbitBroker):
        self.broker = broker

    async def publish(self, event_type: str, payload: dict):
        await self.broker.publish(
            payload,
            queue="payments.new",
        )

