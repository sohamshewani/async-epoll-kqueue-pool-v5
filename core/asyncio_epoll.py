import asyncio
import os
import signal

from .connection_pool import ConnectionPool
from .network_handler import NetworkHandler
from .event_loop import EventLoop


class AsyncIOEpoll(EventLoop):
    def __init__(self, max_connections=100):
        super().__init__(max_connections)
        self.epoll_fd = os.epoll()

    async def handle_events(self):
        events = self.epoll_fd.poll()
        for fd, event in events:
            if event & (os.EPOLLIN | os.EPOLLPRI):
                await self.handle_read(fd)
            if event & os.EPOLLOUT:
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