from pydantic import BaseModel
from typing import List, Dict
import json


def read_db():
    with open('database.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def write_db(users: List[Dict]):
    with open('database.json', 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def get_user_by_id(user_id: int):
    users = read_db()
    for user in users:
        if user['id'] == user_id:
            return user
    return None

def post_user(user: dict):
    users = read_db()
    users.append(user)
    write_db(users)

def put_user(user_id: int, new_user: Dict):
    users = read_db()
    for user in users:
        if user['id'] == user_id:
            user.update(new_user)
            write_db(users)
            return True
    return False

def delete_user(user_id: int):
    users = read_db()
    new_users = [u for u in users if u['id'] != user_id]
    if len(new_users) == len(users):
        return False
    write_db(new_users)
    return True
