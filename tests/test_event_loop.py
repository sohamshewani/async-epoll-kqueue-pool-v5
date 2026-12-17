import pytest
from core.event_loop import EventLoop


@pytest.fixture
async def event_loop(request):
    loop = EventLoop(max_connections=10)
    yield loop
    await loop.close()


async def test_event_loop_start(event_loop):
    await event_loop.start()
