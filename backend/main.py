from rag.qa_chain import ask_agroai
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from ml.predict import predict_crop_details

app = FastAPI(
    title="AgroAI",
    description="AI-Based Intelligent Crop Recommendation System",
    version="1.0.0"
)

# Enable communication with React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CropInput(BaseModel):
    N: float = Field(..., ge=0)
    P: float = Field(..., ge=0)
    K: float = Field(..., ge=0)
    temperature: float
    humidity: float = Field(..., ge=0, le=100)
    ph: float = Field(..., ge=0, le=14)
    rainfall: float = Field(..., ge=0)


@app.get("/")
def home():
    return {
        "message": "Welcome to AgroAI!",
        "status": "Running successfully"
    }


@app.post("/predict")
def predict(input_data: CropInput):

    result = predict_crop_details(
        N=input_data.N,
        P=input_data.P,
        K=input_data.K,
        temperature=input_data.temperature,
        humidity=input_data.humidity,
        ph=input_data.ph,
        rainfall=input_data.rainfall
    )

    return result


from pydantic import BaseModel


class ChatInput(BaseModel):
    message: str


@app.post("/chat")
def chat_with_agroai(data: ChatInput):

    answer = ask_agroai(data.message)

    return {
        "question": data.message,
        "answer": answer
    }
