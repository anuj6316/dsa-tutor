## 2026-02-04 - Blocking Operations in Async Endpoints
**Learning:** Synchronous `time.sleep()` calls within `async def` FastAPI endpoints block the entire event loop, defeating the purpose of asynchronous concurrency.
**Action:** Always replace blocking I/O or sleep calls with their `asyncio` equivalents (e.g., `await asyncio.sleep()`) in async functions.
