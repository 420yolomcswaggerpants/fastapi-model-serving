# FastAPI Model Serving

A production-style API for serving a fine-tuned Nimbus Coffee model using FastAPI.

## What It Does
- Loads a fine-tuned Qwen 2.5 model at startup
- Exposes a POST /answer endpoint for question answering
- Exposes a GET /health endpoint for monitoring
- Returns answers as JSON responses

## How It Works

1. **Startup** - loads teokenizer and model from HuggingFace
2. **POST /answer** - recieves a question, generates answer, returns JSON
3. **GET /health** - returns status for monitoring

## API Endpoints

### POST /answer
Request:
'''json
{
    "question": "What coffees do you sell?"
}

Response:
'''json
{
    "answer": "We sell light roasts at $20 and dark roasts at $25."
}

### GET /health
'''json
{
    "status": "healthy"
}

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Transformers
- PyTorch
- Pydantic
- HuggingFace Hub

## Why FastAPI Instead of Streamlit

Streamlit is for demos. FastAPI is for production. This endpoint can be called by any application—web apps, mobile apps, other services. This is how real AI systems integrate with the world.

Key differences:
- Streamlit builds UI inside Python script
- FastAPI builds API endpoints other programs call
- FastAPI supports authentication, rate limiting, load balancing
- FastAPI is standard for production ML serving
- FastAPI separates the model from the interface—any frontend can connect

## Setup

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `uvicorn main:app --reload`
4. Open: `http://localhost:8000/docs`
5. Test the /answer endpoint with:

```json
{
  "question": "What coffees do you sell?"
}

## Skills Demonstrated
- Rest API design
- Model serving
- Pydantic validation
- Production validation
- Production deployment patterns
- JSON response handling
- API documentation
- Health check endpoints
- Integration-ready AI systems