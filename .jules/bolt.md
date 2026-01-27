## 2026-01-27 - Blocking Sleep in Async Endpoint
**Learning:** Found `time.sleep()` used inside an `async def` FastAPI endpoint. This blocks the entire event loop, negating the benefits of `async` and preventing concurrency.
**Action:** Always check for blocking synchronous calls (IO, sleep) in `async` functions and replace them with their `await`able counterparts (e.g., `asyncio.sleep()`).
