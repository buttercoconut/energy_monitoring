# MQTT client – subscribes to topics and writes readings to DB
# -------------------------------------

import asyncio
import json
from paho.mqtt import client as mqtt_client
from .config import settings
from .database import SessionLocal
from .models import Reading, Device
from datetime import datetime

client = mqtt_client.Client()

async def connect_mqtt():
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT broker")
            client.subscribe(settings.MQTT_TOPIC)
        else:
            print(f"Failed to connect, return code {rc}")

    def on_message(client, userdata, msg):
        payload = msg.payload.decode("utf-8")
        try:
            data = json.loads(payload)
            # Expected payload: {"device_id": 1, "timestamp": "2023-10-01T12:00:00Z", "power": 123.4}
            asyncio.create_task(store_reading(data))
        except Exception as e:
            print(f"Error processing message: {e}")

    client.on_connect = on_connect
    client.on_message = on_message
    client.connect("localhost", 1883, 60)
    client.loop_start()

async def store_reading(data):
    async with SessionLocal() as session:
        # Ensure device exists
        device = await session.get(Device, data["device_id"])
        if not device:
            # Create a placeholder device
            device = Device(device_id=data["device_id"], name=f"Device {data["device_id"]}")
            session.add(device)
            await session.commit()
            await session.refresh(device)
        reading = Reading(
            device_id=device.id,
            timestamp=datetime.fromisoformat(data["timestamp"]),
            power=data["power"],
        )
        session.add(reading)
        await session.commit()

async def main():
    await connect_mqtt()
    # Keep the script running
    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
