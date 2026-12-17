import asyncio


class NetworkHandler:
    def __init__(self):
        self.reader = None
        self.writer = None

    async def read(self):
        data = await self.reader.read(1024)
        if not data:
            raise ConnectionResetError('Connection closed by peer')

    async def write(self):
        data = b'Hello, client!\n'
        self.writer.write(data)
        await self.writer.drain()

    async def close(self):
        if self.writer:
            self.writer.close()
            await self.writer.wait_closed()