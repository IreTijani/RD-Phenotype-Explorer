from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.phenotype_matcher import get_similarity

app = FastAPI()
class PhenotypeRequest(BaseModel):
    phenotypes: list[str]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "backend is running!"}

@app.post("/phenotypes")
def submit_phenotypes(request: PhenotypeRequest):
    return get_similarity(request.phenotypes)

