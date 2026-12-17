import asyncio
from .network_handler import NetworkHandler
from .event_loop import EventLoop


class ConnectionPool:
    def __init__(self, max_connections=100):
        self.max_connections = max_connections
        self._pool = []
        self._free_connections = []

    async def acquire(self):
        if self._free_connections:
            return self._free_connections.pop()
        if len(self._pool) < self.max_connections:
            connection = await self.create_connection()
            self._pool.append(connection)
            return connection
        else:
            raise Exception('No available connections')

    async def release(self, connection):
        if connection not in self._free_connections:
            self._free_connections.append(connection)

    async def create_connection(self):
        return NetworkHandler()
