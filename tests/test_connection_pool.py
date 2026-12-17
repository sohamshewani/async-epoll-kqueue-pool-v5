import pytest
from core.connection_pool import ConnectionPool
from core.network_handler import NetworkHandler


@pytest.fixture
async def connection_pool():
    pool = ConnectionPool(max_connections=10)
    yield pool
    await pool.close()


async def test_connection_pool_acquire(connection_pool):
    handler = await connection_pool.acquire()
    assert handler in connection_pool._free_connections
    await connection_pool.release(handler)
    assert handler in connection_pool._free_connections


async def test_connection_pool_max_connections(connection_pool):
    for _ in range(connection_pool.max_connections):
        handler = await connection_pool.acquire()
    with pytest.raises(Exception):
        await connection_pool.acquire()
