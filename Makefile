TESTS = tests/test_asyncio_epoll.py tests/test_asyncio_kqueue.py tests/test_connection_pool.py tests/test_network_handler.py tests/test_event_loop.py

all:
	make test

test:
	for f in $(TESTS); do python3 $$f; done
