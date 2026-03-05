from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Tell the backend to trust your local Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Hello from the Omarchy Python Backend!"}

# Create a new route that returns a list of 3 random superhero names
@app.get("/superheroes")
def get_superheroes():
    return {
        "roster": [
            "Superman",
            "Wonder Woman",
            "Batman"
        ]
    }