import asyncio
import websockets

HOST = "127.0.0.1"
PORT = 8765

async def handle(ws):
    print("client connected")

    async for raw in ws:
        print("received:", raw)
        # TODO: відправити відповідь клієнту "ok"
        await ws.send("ok")

async def main():
    print(f"listening on ws://{HOST}:{PORT}")

    # TODO: запусти сервер websockets.serve(handle, HOST, PORT)
    # і тримай його живим
    async with websockets.serve(handle, HOST, PORT):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())