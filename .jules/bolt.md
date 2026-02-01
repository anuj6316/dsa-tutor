## 2026-02-01 - Blocking I/O in Async Endpoints
**Learning:** Using synchronous `time.sleep()` inside an `async def` FastAPI endpoint blocks the main event loop, causing the server to process requests serially instead of concurrently.
**Action:** Always replace blocking sleep calls with `await asyncio.sleep()` in asynchronous code.
