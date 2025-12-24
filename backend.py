from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from ai_agent import get_response_from_ai_agent
import warnings

# Filter out the specific Pydantic/LangChain shadowing warnings
warnings.filterwarnings("ignore", message='Field name ".*" shadows an attribute in parent "BaseTool"')

class RequestState(BaseModel):
    model_name: str
    model_provider: str
    system_prompt: str
    messages: List[str]
    allow_search: bool


ALLOWED_MODEL_NAMES = [
    "llama-3.3-70b-versatile",
    "mixtral-8x7b-32768",
    "gpt-4o-mini"
]

app = FastAPI(title="LangGraph AI Agent")

@app.post("/chat")
async def chat_endpoint(request: RequestState):
    if request.model_name not in ALLOWED_MODEL_NAMES:
        return {"error": "Invalid model name"}

    response = get_response_from_ai_agent(
        llm_id=request.model_name,
        provider=request.model_provider,
        system_prompt=request.system_prompt,
        query=request.messages[-1],  # ✅ FIX
        allow_search=request.allow_search,
    )

    return {"response": response}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
