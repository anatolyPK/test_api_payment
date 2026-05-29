import asyncio
from faststream.rabbit import RabbitBroker

from infrastructure.messaging.rabbit_publisher import RabbitPublisher
from infrastructure.messaging.outbox_publisher import OutboxPublisher

broker = RabbitBroker("amqp://guest:guest@rabbitmq:5672/")


async def main():
    publisher = RabbitPublisher(broker)
    outbox = OutboxPublisher(publisher)
    await asyncio.sleep(15)

    await broker.start()
    await outbox.run()


if __name__ == "__main__":
    asyncio.run(main())

