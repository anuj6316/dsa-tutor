## 2024-10-24 - [FastAPI Blocking Sleep Anti-Pattern]
**Learning:** Detected `time.sleep()` inside an `async def` FastAPI endpoint. This blocks the entire event loop, negating concurrency benefits and causing requests to handle sequentially.
**Action:** Always replace blocking I/O or sleep calls with `await asyncio.sleep()` or run blocking code in a separate thread using `run_in_executor` in async endpoints.
