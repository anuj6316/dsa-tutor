## 2024-05-22 - [Async Sleep Optimization]
**Learning:** Synchronous `time.sleep()` in `async` FastAPI endpoints blocks the entire event loop, destroying concurrency. Replacing it with `await asyncio.sleep()` allows the loop to switch contexts, significantly improving throughput for I/O-bound tasks.
**Action:** Always audit `async` endpoints for blocking calls like `time.sleep` or heavy CPU operations.
