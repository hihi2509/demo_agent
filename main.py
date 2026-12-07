import os 
from fastapi import FastAPI, Header, HTTPException 
from pydantic import BaseModel 
from agent import ask_agent

app = FastAPI()

class Request(BaseModel): 
    question: str

@app.post("/ask") 
def ask(data: Request, x_api_key: str = Header(default="")): 
    if x_api_key != os.environ["AGENT_API_KEY"]: 
        raise HTTPException(status_code=401) 
    answer = ask_agent(data.question) 
    return {"answer": answer}