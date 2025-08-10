from fastapi import FastAPI
from tasks import send_email

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FastAPI is running!"}

@app.post("/email/")
def trigger_email(email: str):
    send_email.delay(email)
    return {"status": "Email task queued"}
