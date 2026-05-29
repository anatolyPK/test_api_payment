import asyncio
from faststream.rabbit import RabbitBroker, RabbitMessage, RabbitQueue
import time

from presentation.consumer.handlers import PaymentHandler

time.sleep(15) 

broker = RabbitBroker("amqp://guest:guest@rabbitmq:5672/")

handler = PaymentHandler()

payments_queue = RabbitQueue(
    "payments.new",
    durable=True,
)

dlq_queue = RabbitQueue(
    "payments.dlq",
    durable=True,
)


@broker.subscriber(payments_queue)
async def process_payment(message: dict, raw_message: RabbitMessage):
    retries = raw_message.headers.get("x-retries", 0)

    try:
        await handler.handle(message)

    except Exception as e:
        if retries >= 3:
            await broker.publish(
                message,
                routing_key="payments.dlq",
            )
            return

        await broker.publish(
            message,
            routing_key="payments.new",
            headers={"x-retries": retries + 1},
        )


@broker.subscriber(dlq_queue)
async def dead_letter_handler(message: dict):
    print("DLQ message:", message)

async def main():        
    await asyncio.sleep(15)
    await broker.start()    
    try:   
        await asyncio.Event().wait()    
    finally:        
        await broker.stop()

if __name__ == "__main__":    
    asyncio.run(main())
