def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    dy = 0
    for path in paths:
        dx = 1
        for i in range(len(path)):
            dx *= path[i]
        dy += dx
    return dy
