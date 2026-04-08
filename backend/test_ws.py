import asyncio
import websockets
import json

async def listen():
    uri = "ws://127.0.0.1:8000/ws/alerts"
    
    print("Connecting to WebSocket...")
    
    async with websockets.connect(uri) as websocket:
        print("✅ Connected! Waiting for alerts...\n")

        while True:
            try:
                message = await websocket.recv()
                data = json.loads(message)
                print("🚨 ALERT RECEIVED:")
                print(data, "\n")
            except Exception as e:
                print("Connection error:", e)
                break

asyncio.run(listen())