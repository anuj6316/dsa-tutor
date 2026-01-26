# Bolt's Journal

## 2024-05-22 - [Async Blocking Anti-pattern]
**Learning:** Found `time.sleep()` in `async def` FastAPI endpoint. This blocks the main thread and defeats the purpose of async, serializing all requests.
**Action:** Replace with `await asyncio.sleep()` to yield control to the event loop.
