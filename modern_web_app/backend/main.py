from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import asyncio

app = FastAPI(title="DSA Tutor API", description="API for generating DSA teaching plans")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Mock response for testing
MOCK_RESPONSE = {
    "problem_type": "sorting_searching.binary_search",
    "steps": [
        {
            "context_needed": ["concept"],
            "id": 1,
            "task": "Define binary search and describe the conditions under which it can be applied.",
            "type": "definition"
        },
        {
            "context_needed": ["diagrams", "example"],
            "id": 2,
            "task": "Illustrate a step-by-step visual example of binary search on a sorted array.",
            "type": "visualization"
        },
        {
            "context_needed": ["code_examples"],
            "id": 3,
            "task": "Write a simple iterative implementation of binary search in a programming language of choice.",
            "type": "implementation"
        },
        {
            "context_needed": ["concept"],
            "id": 4,
            "task": "Analyze the time and space complexity of the binary search algorithm.",
            "type": "complexity"
        },
        {
            "context_needed": ["problem_sets"],
            "id": 5,
            "task": "Provide two practice problems: one to find the first occurrence of a target, and another to handle duplicate targets.",
            "type": "practice"
        }
    ]
}

class GenerationRequest(BaseModel):
    question: str
    category: str
    pattern: str
    difficulty: str

class Step(BaseModel):
    id: int
    type: str
    task: str
    context_needed: Optional[List[str]] = None

class TeachingPlan(BaseModel):
    problem_type: str
    steps: List[Step]

@app.post("/generate", response_model=TeachingPlan)
async def generate_plan(request: GenerationRequest):
    # Simulate processing time
    # OPTIMIZATION: Use asyncio.sleep() instead of time.sleep() to avoid blocking the event loop.
    # This allows other requests to be processed concurrently while this request is waiting.
    await asyncio.sleep(1)

    # In a real app, we would call the model here:
    # prompt = format_prompt(request.question, request.category, request.pattern, request.difficulty)
    # output = model.generate(prompt)
    # return json.loads(output)

    return MOCK_RESPONSE

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
