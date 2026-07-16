from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag import loadfile
from contextlib import asynccontextmanager
from aiagent import startup, shutdown, call

@asynccontextmanager
async def running(app: FastAPI):
    await startup()
    yield
    await shutdown()

app=FastAPI(running=running)

class userinput(BaseModel):
    text: str

class load(BaseModel):
    path: str

@app.post('/')
async def main():
    return {'status': 200}

@app.post('/ai')
async def runai(payload: userinput):
    try:
        result=await call(payload.text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post('/load')
async def load(payload: load):
    try:
        chunk_count = loadfile(payload.path)
        return {"status": "loaded", "chunks": chunk_count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
