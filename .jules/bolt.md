## 2026-02-02 - Blocking Sleep in Async Endpoint
**Learning:** Found `time.sleep()` inside an `async def` FastAPI endpoint. This blocks the entire event loop, negating the benefits of `async/await` and serializing concurrent requests.
**Action:** Always verify `async` functions use `await asyncio.sleep()` instead of `time.sleep()`. Use static analysis to catch blocking calls in async contexts.
