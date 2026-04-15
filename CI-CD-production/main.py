from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from ECS 🚀"}

@app.get("/health")
def health():
    return {"status": "App is healthy"}