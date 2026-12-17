# async-epoll-kqueue-pool: A High-Performance Asynchronous I/O Pool for Python

## Badges

![GitHub License](https://img.shields.io/github/license/async-epoll-kqueue-pool/async-epoll-kqueue-pool.svg)
![GitHub Workflow Status](https://img.shields.io/github/workflow/status/async-epoll-kqueue-pool/async-epoll-kqueue-pool/Python%20package%20build%20and%20test)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/async-epoll-kqueue-pool)
![PyPI - Downloads](https://img.shields.io/pypi/dm/async-epoll-kqueue-pool)

## Executive Overview & Problem Statement

`async-epoll-kqueue-pool` is a high-performance, asynchronous I/O pool library for Python, designed to handle I/O-bound tasks efficiently across different operating systems. This library provides a robust solution for managing I/O operations using the `epoll` (Linux) and `kqueue` (macOS) mechanisms, which are highly optimized for I/O multiplexing. The primary goal is to address the need for scalable and efficient I/O handling in modern enterprise applications, where large numbers of concurrent connections and high throughput are critical.

### Problem Statement
In today's high-traffic web and network applications, handling a large number of concurrent connections efficiently is crucial for performance and scalability. Traditional synchronous I/O operations are often a bottleneck, leading to performance degradation and resource contention. Asynchronous I/O mechanisms, such as `epoll` and `kqueue`, offer a solution by allowing applications to handle multiple I/O operations concurrently without blocking.

However, implementing an asynchronous I/O system from scratch can be complex and error-prone. `async-epoll-kqueue-pool` aims to provide a reliable, efficient, and easy-to-use asynchronous I/O pool, abstracting away the complexity of these mechanisms and providing a clean API for developers.

## ASCII Architecture / Flow Diagram

```plaintext
+---------------------+                     +---------------------+
|    Application      |                     |  Async I/O Pool     |
|  (HTTP/Other Server)|                     |  (epoll/kqueue)     |
+---------------------+                     +---------------------+
       |                                      |
       v                                      v
+---------------------+  +-------------------+  +-------------------+
|  Worker Processes   |  |  Event Loop       |  |  I/O Operations   |
| (epoll/kqueue I/O)  |  |  (epoll/kqueue)   |  | (Reading/Writing)|
+---------------------+  +-------------------+  +-------------------+
       ^                                      ^                   ^
       |                                      |                   |
       +--------------------------------------|-------------------+
                                                |
                                                v
                                          +-----------------+
                                          |  Resource Pool  |
                                          +-----------------+
```

## Algorithmic & Design Decisions

### Concurrency Model
The concurrency model used in `async-epoll-kqueue-pool` is based on the event-driven architecture, where the application defines tasks that can be executed asynchronously. The event loop continuously monitors I/O operations using `epoll` or `kqueue`, and when an event is triggered, the appropriate task is executed by a worker process.

### Data Structures
- **Event Queue**: A data structure that stores events to be processed by the event loop. Events are added by the application and removed when they are handled.
- **Worker Pool**: A pool of worker processes that are responsible for executing tasks. The pool size can be configured to match the available resources.
- **Resource Pool**: A shared pool of resources (sockets, files, etc.) that can be reused by worker processes.

### Trade-offs
- **Cross-Platform Support**: The library supports both `epoll` and `kqueue`, allowing it to be used on Linux and macOS. However, this introduces complexity in implementation and testing.
- **Performance**: The use of `epoll` and `kqueue` provides excellent performance, but their implementation details can vary between operating systems.
- **Ease of Use**: By providing a high-level API, the library aims to make asynchronous programming more accessible to developers. However, this comes at the cost of some flexibility in how the underlying mechanisms are used.

## Installation, Build Instructions & CLI Command Recipes

### Requirements
- Python 3.7 or higher
- `setuptools` and `wheel` for building the package

### Installation
You can install `async-epoll-kqueue-pool` using `pip`:

```sh
pip install async-epoll-kqueue-pool
```

### Build Instructions
To build the package from source, follow these steps:

1. Clone the repository:

    ```sh
    git clone https://github.com/async-epoll-kqueue-pool/async-epoll-kqueue-pool.git
    cd async-epoll-kqueue-pool
    ```

2. Install dependencies:

    ```sh
    pip install -r requirements.txt
    ```

3. Build the package:

    ```sh
    python setup.py bdist_wheel
    ```

4. Install the package from the build directory:

    ```sh
    pip install dist/async-epoll-kqueue-pool-<version>.whl
    ```

### CLI Command Recipes

Here are some common CLI commands to get started:

- **Run a simple server**:

    ```sh
    python -m async-epoll-kqueue-pool.example_server --host 0.0.0.0 --port 8000
    ```

- **Run a benchmark**:

    ```sh
    python -m async-epoll-kqueue-pool.benchmark --concurrency 1000
    ```

## Test Coverage & Benchmark Results

### Test Coverage
The library includes comprehensive test coverage to ensure reliability and correctness. You can run the tests using the following command:

```sh
pytest
```

### Benchmark Results
The library has been benchmarked against other asynchronous I/O libraries, and the results show significant performance improvements. The benchmarking framework used is `asyncio-benchmarks`, which provides a standardized way to measure the performance of different I/O mechanisms.

For detailed benchmark results, refer to the `benchmarks` directory in the repository.

--- 

This README provides a comprehensive overview of the `async-epoll-kqueue-pool` library, including installation, test coverage, and benchmark results.