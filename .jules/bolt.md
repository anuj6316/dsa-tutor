## 2024-05-23 - [Blocking Async Sleep]
**Learning:** Using `time.sleep()` inside an `async def` FastAPI endpoint blocks the main event loop, forcing sequential processing of requests.
**Action:** Replace all synchronous `time.sleep()` calls in async functions with `await asyncio.sleep()` to enable proper concurrency.
