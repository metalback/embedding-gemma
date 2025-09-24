from fastapi import FastAPI
from pydantic import BaseModel
from huggingface_hub import hf_hub_download
import onnxruntime as ort
from transformers import AutoTokenizer
import numpy as np

# Modelo ONNX desde Hugging Face (público)
MODEL_ID = "onnx-community/embeddinggemma-300m-ONNX"

# Descargar modelo y pesos
model_path = hf_hub_download(MODEL_ID, subfolder="onnx", filename="model.onnx")
hf_hub_download(MODEL_ID, subfolder="onnx", filename="model.onnx_data")

# Crear sesión ONNX
session = ort.InferenceSession(model_path)

# Tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)

# Prefijos
prefixes = {
    "query": "task: search result | query: ",
    "document": "title: none | text: ",
}

# FastAPI
app = FastAPI()

class EmbedRequest(BaseModel):
    text: str
    mode: str = "document"  # "query" o "document"

@app.post("/embed")
def embed(req: EmbedRequest):
    prefix = prefixes.get(req.mode, prefixes["document"])
    text = prefix + req.text

    tokens = tokenizer([text], padding=True, return_tensors="np")
    _, sentence_embedding = session.run(None, tokens.data)

    embedding = sentence_embedding[0].tolist()
    return {"embedding": embedding}