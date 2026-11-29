import json
import os
from urllib.parse import parse_qsl
import sqlite3
import time
import random


from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone
import hashlib
import hmac

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

app = FastAPI()
app.add_middleware(CORSMiddleware,
allow_origins=["*"],
allow_credentials=False,
allow_methods=["*"],
allow_headers=["*"],)
class Edittreing(BaseModel):
    initData: str
    treing_id: str
    type: str
    name: str
    time: str
    exercises: str = ""
class WorkoutIn(BaseModel):
    initData: str
    type: str
    name: str
    time: str
    data: str
    exercises: str = ""

class InitDataOnly(BaseModel):
    initData: str

class InitDataanddata(BaseModel):
    initData: str
    data: str
class InitDataandidtreing(BaseModel):
    initData: str
    treing_id: str

@app.post("/add_tr")
async def add_traing(body: WorkoutIn):
    pairs = dict(parse_qsl(body.initData))
    user = json.loads(pairs["user"])
    got_hash = pairs.pop("hash")

    data_check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(calc_hash, got_hash):
        return {"ok": False, "error": "bad hash"}
    conn = sqlite3.connect(r"C:\Users\User\PycharmProjects\PythonProject1aa\sportdiary_bot.db")
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO planned_trainings (user_id, data, type, name, time, exercise) VALUES (?, ?, ?, ?, ?, ?)", (user["id"], body.data, body.type, body.name, body.time, body.exercises)
    )
    print(body.data, body.type, body.time)
    conn.commit()
    conn.close()
    return  {"ok": True}

@app.post("/show_tr")
async def show_tr(body: InitDataOnly):
    pairs = dict(parse_qsl(body.initData))
    user = json.loads(pairs["user"])
    got_hash = pairs.pop("hash")

    data_check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(calc_hash, got_hash):
        return {"ok": False, "error": "bad hash"}

    conn = sqlite3.connect(r"C:\Users\User\PycharmProjects\PythonProject1aa\sportdiary_bot.db")
    cur = conn.cursor()
    cur.execute(
        "SELECT data from planned_trainings WHERE user_id = ?", (user["id"],)
    )
    traing = cur.fetchall()
    traing = [x[0] for x in traing]
    conn.commit()
    conn.close()
    return {"ok": True, "traing": traing}

@app.post("/day_btn_inf")
async def day_btn_inf(body: InitDataanddata):
    pairs = dict(parse_qsl(body.initData))
    user = json.loads(pairs["user"])
    got_hash = pairs.pop("hash")

    data_check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(calc_hash, got_hash):
        return {"ok": False, "error": "bad hash"}
    conn = sqlite3.connect(r"C:\Users\User\PycharmProjects\PythonProject1aa\sportdiary_bot.db")
    cur = conn.cursor()
    cur.execute(
        "SELECT type, name, time, exercise, id from planned_trainings WHERE user_id = ? and data = ?", (user["id"], body.data)
    )
    rows = cur.fetchall()
    traing_info = []
    for row in rows:
        traing_info.append({
            "type": row[0],
            "name": row[1],
            "time": row[2],
            "exercise": row[3],
            "id_treing": row[4]
        })


    conn.commit()
    conn.close()
    return {"ok": True, "traing_info": traing_info}
@app.post("/delete_treing")
async def delete_treing(body: InitDataandidtreing):
    pairs = dict(parse_qsl(body.initData))
    user = json.loads(pairs["user"])
    got_hash = pairs.pop("hash")

    data_check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(calc_hash, got_hash):
        return {"ok": False, "error": "bad hash"}
    conn = sqlite3.connect(r"C:\Users\User\PycharmProjects\PythonProject1aa\sportdiary_bot.db")
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM planned_trainings WHERE id = ? AND user_id = ?", (body.treing_id, user["id"])
    )
    conn.commit()
    conn.close()
    return {"ok": True}

@app.post("/change_treing")
async def change_treing(body: Edittreing):
    pairs = dict(parse_qsl(body.initData))
    user = json.loads(pairs["user"])
    got_hash = pairs.pop("hash")

    data_check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    calc_hash = hmac.new(secret, data_check.encode(), hashlib.sha256).hexdigest()

    if not hmac.compare_digest(calc_hash, got_hash):
        return {"ok": False, "error": "bad hash"}
    conn = sqlite3.connect(r"C:\Users\User\PycharmProjects\PythonProject1aa\sportdiary_bot.db")
    cur = conn.cursor()
    cur.execute(
        "UPDATE planned_trainings SET type = ?, name = ?, time = ?, exercise = ? WHERE id = ? AND user_id = ?", (body.type, body.name, body.time, body.exercises, body.treing_id, user["id"])
    )
    conn.commit()
    conn.close()
    return {"ok": True}
uvicorn.run(app, host="0.0.0.0", port=7040)