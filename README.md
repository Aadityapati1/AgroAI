# AgroAI 🌱

AgroAI is an AI-powered crop recommendation and agricultural assistance system built using Machine Learning, Retrieval-Augmented Generation (RAG), and Generative AI.

The project helps users identify suitable crops based on soil and weather parameters and provides answers to agriculture-related questions using information retrieved from agricultural documents.


## ✨ Key Features

- **Crop Recommendation:** Predicts suitable crops using soil nutrients and environmental conditions.
- **Machine Learning:** Uses a trained Random Forest classification model.
- **AI Agricultural Chatbot:** Answers agriculture-related questions using Gemini.
- **RAG Pipeline:** Retrieves relevant information from agricultural PDF documents.
- **Vector Database:** Uses ChromaDB to store and retrieve document embeddings.
- **Hugging Face Embeddings:** Uses the `all-MiniLM-L6-v2` model for text embeddings.
- **REST API:** Provides backend services through FastAPI.
- **Interactive Frontend:** Built with React and Vite.

## 🛠️ Tech Stack

### Machine Learning
- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest Classifier

### Generative AI and RAG
- Google Gemini API
- LangChain
- Hugging Face Sentence Transformers
- ChromaDB
- PyPDF

### Backend
- FastAPI
- Pydantic

### Frontend
- React.js
- Vite
- CSS

### Tools
- VS Code
- Git and GitHub

## 📁 Project Structure

```text
AgroAI/
│
├── agent/                 # AI agent components
├── backend/               # FastAPI backend
├── data/                  # Dataset and agricultural PDF documents
│   └── chroma_db/         # ChromaDB vector database
├── frontend/              # React + Vite frontend
├── ml/                    # Machine learning code
├── models/                # Trained ML model
├── rag/                   # RAG pipeline
├── utils/                 # Utility functions
│
├── .env.example           # Example environment variables
├── .gitignore
├── requirements.txt
└── README.md

## 🤖 Machine Learning Model

AgroAI uses a Random Forest Classifier trained on the Crop Recommendation dataset.

**Input Features:**
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

**Target:** 22 crop categories.

**Model Performance:**
- Algorithm: Random Forest
- Test Accuracy: 99.55%
- Test Dataset: 440 records

The model was evaluated on a held-out test dataset. Its predictions should be treated as recommendations, not guarantees of crop yield.

## 📚 Retrieval-Augmented Generation (RAG)

AgroAI uses RAG to answer agriculture-related questions using information from agricultural PDF documents.

**RAG Workflow:**

1. Load agricultural PDF documents using PyPDF.
2. Split extracted text into smaller chunks.
3. Generate embeddings using Hugging Face's `all-MiniLM-L6-v2`.
4. Store embeddings in ChromaDB.
5. Retrieve relevant document chunks based on the user's question.
6. Pass the retrieved context to Gemini to generate an answer.

This approach helps the chatbot provide context-based answers rather than relying only on the language model's general knowledge.

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/predict` | Predicts a suitable crop from input parameters |
| POST | `/chat` | Answers agricultural questions using the RAG chatbot |
| GET | `/docs` | Opens interactive FastAPI documentation |

## 🚀 Future Enhancements

- Integration with real-time weather data.
- Support for more agricultural datasets.
- Improved crop recommendations using regional soil information.
- Expansion of the agricultural knowledge base.
- Development of a LangGraph-based AI agent for agricultural assistance.

## ⚠️ Disclaimer

AgroAI is an educational and experimental project.

- Crop recommendations are based on a machine learning model trained on a dataset and may not reflect actual field conditions.
- Prediction probabilities do not guarantee crop success or yield.
- AI-generated agricultural answers may contain inaccuracies.
- Users should verify important agricultural decisions with qualified agricultural experts.

## 👨‍💻 Author

Developed as a personal project to explore Machine Learning, Generative AI, RAG, and full-stack development.