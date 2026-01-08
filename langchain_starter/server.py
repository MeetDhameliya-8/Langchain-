from dotenv import load_dotenv
load_dotenv()  # MUST be before importing chains/basic_chain env usage

import os
import base64
from io import BytesIO

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel


#error warning related to image
from fastapi import HTTPException
from google.genai import errors as genai_errors


from prompts.image_prompt import build_image_prompt
from chains.basic_chain import run_basic_chain

# Google Imagen (Gemini API) client
from google import genai
from google.genai import types
from PIL import Image


API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise RuntimeError("Set GEMINI_API_KEY or GOOGLE_API_KEY in your environment/.env")

# Create client once (fast)
genai_client = genai.Client(api_key=API_KEY)

# Choose an Imagen model from Google docs:
# e.g. 'imagen-4.0-generate-001' (current example in docs)
IMAGEN_MODEL = os.getenv("IMAGEN_MODEL") or "imagen-4.0-generate-001"

app = FastAPI(title="Sportshot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve UI/static
app.mount("/static", StaticFiles(directory="web"), name="static")

@app.get("/")
def serve_ui():
    return FileResponse("web/index.html")

class ChatIn(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(payload: ChatIn):
    reply = run_basic_chain(payload.message)
    return {"reply": reply}

class ImageIn(BaseModel):
    query: str



@app.post("/image")
def image(payload: ImageIn):
    prompt = build_image_prompt(payload.query)

    try:
        resp = genai_client.models.generate_images(
            model=IMAGEN_MODEL,
            prompt=prompt,
            config=types.GenerateImagesConfig(number_of_images=1),
        )
    except genai_errors.ClientError as e:
        # Friendly, actionable error for UI
        raise HTTPException(
            status_code=402,
            detail="Image generation is not available on this key/project. Google Imagen currently requires a billed account."
        )

    if not resp.generated_images:
        raise HTTPException(status_code=500, detail="No image generated.")

    pil_img = resp.generated_images[0].image
    buf = BytesIO()
    pil_img.save(buf, format="PNG")
    img_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    return {"image_prompt": prompt, "image_base64": img_b64}
