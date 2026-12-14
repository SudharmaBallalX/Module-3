from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent import stream_agent, sessions

app = FastAPI(title="Sudharma's Agent")

STATIC_DIR = Path(__file__).parent / "static"
STATIC_DIR.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class ChatRequest(BaseModel):
    message: str
    session_id: str = "default"


@app.get("/")
def serve_ui():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/chat")
def chat_stream(req: ChatRequest):
    return StreamingResponse(
        stream_agent(req.message, session_id=req.session_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        },
    )


@app.post("/api/reset")
def reset_chat(session_id: str = Query(default="default")):
    sessions.pop(session_id, None)
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)