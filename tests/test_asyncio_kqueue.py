import pytest
from core.asyncio_kqueue import AsyncIOKqueue
from core.connection_pool import ConnectionPool
from core.network_handler import NetworkHandler


@pytest.fixture
async def event_loop(request):
    loop = AsyncIOKqueue(max_connections=10)
    yield loop
    await loop.close()


@pytest.fixture
async def handler(event_loop):
    handler = NetworkHandler()
    yield handler
    await handler.close()


@pytest.fixture
async def connection_pool(event_loop):
    pool = ConnectionPool(max_connections=10)
    yield pool
    await pool.close()


async def test_kqueue_read(event_loop, handler, connection_pool):
    handler = await connection_pool.acquire()
    handler.reader = asyncio.StreamReader()
    handler.writer = asyncio.StreamWriter(None, handler.reader, None, None)
    event_loop._handlers[1] = handler
    event_loop.kqueue.register(1, os.KQ_FILTER_READ)
    await event_loop.handle_events()
    assert handler.reader.can_read_now()


async def test_kqueue_write(event_loop, handler, connection_pool):
    handler = await connection_pool.acquire()
    handler.reader = asyncio.StreamReader()
    handler.writer = asyncio.StreamWriter(None, handler.reader, None, None)
    event_loop._handlers[1] = handler
    event_loop.kqueue.register(1, os.KQ_FILTER_WRITE)
    await event_loop.handle_events()
    assert handler.writer.can_write_now()
