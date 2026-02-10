from fastapi import FastAPI

from aula_fastapi.routers import auth, user
from aula_fastapi.schemas import Message

app = FastAPI()

app.include_router(auth.router)
app.include_router(user.router)


@app.get('/', response_model=Message)
def read_root():
    return {'message': 'Olá Mundo!'}
