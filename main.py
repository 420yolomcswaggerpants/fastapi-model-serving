from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

app = FastAPI(title="Nimbus Coffee Model API")

# Load model at startup
model_name = "420yolomcswaggerpants/nimbus-coffee-assistant-0.5b"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

@app.post("/answer", response_model=AnswerResponse)
async def answer_question(request: QuestionRequest):
    prompt = f"### Instruction:\n{request.question}\n\n### Response:\n"
    inputs = tokenizer(prompt, return_tensors="pt")

    outputs = model.generate(
        **inputs,
        max_new_tokens=100,
        temperature=0.3,
        do_sample=True
    )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    response = response.split("### Response:\n")[-1].strip()

    return AnswerResponse(answer=response)

@app.get("#/health")
async def health_check():
    return {"status": "healthy"}