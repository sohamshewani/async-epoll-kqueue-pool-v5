import pytest
from core.network_handler import NetworkHandler


@pytest.fixture
async def handler():
    handler = NetworkHandler()
    yield handler
    await handler.close()


async def test_network_handler_read(handler):
    await handler.read()
    assert handler.reader.can_read_now()


async def test_network_handler_write(handler):
    await handler.write()
    assert handler.writer.can_write_now()
