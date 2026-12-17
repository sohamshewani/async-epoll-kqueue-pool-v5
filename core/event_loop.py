import asyncio
import os
from .connection_pool import ConnectionPool
from .network_handler import NetworkHandler


class EventLoop:
    def __init__(self, max_connections=100):
        self.max_connections = max_connections
        self._handlers = {}
        self._connection_pool = ConnectionPool(self.max_connections)

    async def start(self):
        asyncio.create_task(self._connection_pool.start())
        while True:
            await self.handle_events()

    async def handle_events(self):
        raise NotImplementedError('EventLoop must implement handle_events')

    async def close_connection(self, fd):
        pass
