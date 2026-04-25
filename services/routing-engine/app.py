from fastapi import FastAPI
import json
from router import best_route

app = FastAPI()

@app.get("/optimize-route")
def optimize(amount: float):

    with open("routes.json") as f:
        routes = json.load(f)

    return best_route(routes, amount)