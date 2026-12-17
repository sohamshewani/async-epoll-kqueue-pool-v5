import asyncio
import os
import signal

from .connection_pool import ConnectionPool
from .network_handler import NetworkHandler
from .event_loop import EventLoop


class AsyncIOKqueue(EventLoop):
    def __init__(self, max_connections=100):
        super().__init__(max_connections)
        self.kqueue = os.kqueue()

    async def handle_events(self):
        events = self.kqueue.poll()
        for event in events:
            fd, event_type = event.events
            if event_type & (os.KQ_FILTER_READ | os.KQ_FILTER_VNODE):
                await self.handle_read(fd)
            if event_type & os.KQ_FILTER_WRITE:
                await self.handle_write(fd)

    async def handle_read(self, fd):
        try:
            handler = self._handlers.get(fd)
            await handler.read()
        except Exception as e:
            print(f'Read error: {e}')
            await self.close_connection(fd)

    async def handle_write(self, fd):
        try:
            handler = self._handlers.get(fd)
            await handler.write()
        except Exception as e:
            print(f'Write error: {e}')
            await self.close_connection(fd)

    async def close_connection(self, fd):
        try:
            handler = self._handlers.get(fd)
            await handler.close()
            del self._handlers[fd]
        except Exception as e:
            print(f'Error closing connection: {e}')