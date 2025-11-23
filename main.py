from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class OutfitRequest(BaseModel):
    temperature: float
    occasion: str

@app.get("/")
def root():
    return {"status": "ok", "message": "Agent wardrobe en ligne"}

@app.post("/suggest-outfit")
def suggest_outfit(req: OutfitRequest):
    return {
        "suggestion": "Jean + pull léger + baskets",
        "debug": {
            "temperature": req.temperature,
            "occasion": req.occasion
        }
    }
