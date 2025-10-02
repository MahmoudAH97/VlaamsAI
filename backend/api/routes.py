from fastapi import APIRouter

router = APIRouter()

@router.post("/", tags=["chat"])
async def chat_endpoint(payload: dict):
    # TODO: wrap LLM for Flemish Dutch tutoring
    return {"response": "Hallo!"}

retrieve = APIRouter()

@retrieve.get("/", tags=["rag"])
async def retrieve_endpoint(query: str):
    # TODO: FAISS query implementation
    return {"results": []}
