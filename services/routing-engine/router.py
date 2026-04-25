def route_score(route, amount):

    liquidity_penalty = 0

    if amount > 50000 and route["liquidity"] < 8:
        liquidity_penalty = 5

    return (
        route["cost"] * 0.25 +
        route["latency"] * 0.30 +
        route["risk"] * 0.30 -
        route["liquidity"] * 0.15 +
        liquidity_penalty
    )

def best_route(routes, amount):
    return min(
        routes,
        key=lambda r: route_score(r, amount)
    )