from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
import crud

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    age: int

@app.get('/user/{id}')
async def get_user(id: int):
    user = crud.get_user_by_id(id)
    if user is None:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@app.post('/user')
async def post_user(user: User):
    crud.post_user(user.dict())
    return {'messege': 'User create'}

@app.put('/user/{id}')
async def put_user(id: int, new_user: User):
    user = crud.put_user(id, new_user.dict())
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return {'messege': 'User update'}

@app.delete('/user/{id}')
async def delete_user(id: int):
    deleted = crud.delete_user(id)
    if not deleted:
        raise HTTPException(status_code=404, detail='User not found')
    return {'messege': 'User deleted'}


if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8000, reload=True)
