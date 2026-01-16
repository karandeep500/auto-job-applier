from fastapi import FastAPI

app = FastAPI(title="Auto Job Applier")

@app.get("/health")
def health():
    return {"status": "running"}
