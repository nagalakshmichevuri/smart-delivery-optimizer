def greedy_route(locations):
    route = []
    current = locations[0]

    while locations:
        nearest = min(locations, key=lambda x: abs(x-current))
        route.append(nearest)
        current = nearest
        locations.remove(nearest)

    return route