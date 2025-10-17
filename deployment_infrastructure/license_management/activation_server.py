# activation_server.py - placeholder activation endpoint (fastapi)
from fastapi import FastAPI
app = FastAPI()
@app.get('/activate/{key}')
def activate(key: str):
    return {'status':'activated','key':key}
