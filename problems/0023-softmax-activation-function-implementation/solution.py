import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    m = max(scores)
    exps = [math.exp(v - m) for v in scores]
    tot = sum(exps)
    return [e / tot for e in exps]