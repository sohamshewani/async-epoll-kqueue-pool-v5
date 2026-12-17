import asyncio
from core.event_loop import EventLoop
from core.connection_pool import ConnectionPool
from core.network_handler import NetworkHandler

async def main():
    loop = EventLoop()
    pool = ConnectionPool()
    handler = NetworkHandler()
    # Add example usage here

if __name__ == '__main__':
    asyncio.run(main())