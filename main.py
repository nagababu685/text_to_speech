from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uuid
import os
from empathy_engine import empathy_engine

app = FastAPI(title="The Empathy Engine")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/audio", StaticFiles(directory="audio"), name="audio")

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/synthesize")
async def synthesize(text: str = Form(...)):
    if not text.strip():
        return JSONResponse(status_code=400, content={"error": "Text is required"})
        
    audio_filename = f"{uuid.uuid4()}.mp3"
    audio_filepath = os.path.join("audio", audio_filename)
    
    try:
        result = await empathy_engine.synthesize_speech(text, audio_filepath)
        
        # We rewrite the output_path to be a web URL path
        result["audio_url"] = f"/audio/{audio_filename}"
        
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
