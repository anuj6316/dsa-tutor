## 2026-02-05 - Async Blocking Anti-Pattern
**Learning:** Detected `time.sleep()` inside `async def` FastAPI endpoints. This blocks the entire event loop, defeating the purpose of async/await concurrency.
**Action:** Always verify `async` endpoints use `await asyncio.sleep()` or run blocking operations in a thread pool.
