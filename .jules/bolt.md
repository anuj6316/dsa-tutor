## 2024-05-22 - [Synchronous Sleep in Async Endpoints]
**Learning:** Found `time.sleep()` blocking the event loop in an `async def` FastAPI endpoint. This forces sequential processing even with concurrent clients, negating the benefits of `asyncio`.
**Action:** Always replace blocking I/O or sleep calls with their async equivalents (e.g., `await asyncio.sleep()`) in async functions.
