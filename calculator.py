def compute_average(scores):
    if len(scores) == 0:
        return 0

    total = 0
    for s in scores:
        total += s
    return total / len(scores)
