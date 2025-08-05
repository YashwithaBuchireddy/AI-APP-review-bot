from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import openai
import os
from dotenv import load_dotenv

load_dotenv()

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

class ReviewRequest(BaseModel):
    review: str
    tone: str = "friendly"

@app.post("/generate-reply")
def generate_reply(req: ReviewRequest):
    prompt = f"Generate a {req.tone} reply to this app review:\n\n{req.review}"

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
        )
        return {"reply": response.choices[0].message.content.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def read_root():
    return {"message": "Welcome to the App Review Reply Generator API. Use the /generate-reply endpoint to generate replies to app reviews."}
