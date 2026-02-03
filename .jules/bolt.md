## 2024-05-22 - [FastAPI Async Blocking Anti-Pattern]
**Learning:** `time.sleep()` is a blocking operation that freezes the entire event loop when used inside `async def` FastAPI endpoints, causing sequential processing of concurrent requests.
**Action:** Always verify async endpoints do not contain blocking calls like `time.sleep()`. Use `await asyncio.sleep()` for delays or run blocking code in a thread pool using `run_in_executor`.
