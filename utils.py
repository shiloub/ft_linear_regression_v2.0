def variance(xs):
    mean = sum(xs) / len(xs)
    sum_delta = 0
    for x in xs:
        sum_delta += (x - mean)*(x - mean)
    var = sum_delta / len(xs)
    return var


def covariance(xs, ys):
    meanx = sum(xs) / len(xs)
    meany = sum(ys) / len(ys)
    print(f"meanx = {meanx}, meany = {meany}")
    sum_delta = 0
    for (x, y) in zip(xs, ys):
        sum_delta += (x - meanx) * (y - meany)
    covar = sum_delta / len(xs)
    return covar


def mean_squared_diff(theta0, theta1, points):
    sum = 0
    for (x, y) in points:
        delta = (x * theta1) + theta0 - y
        delta_fiche = (y - (theta1 * x) - theta0)
        sum += delta * delta
    return (sum / len(points))

def f(xs, ys):
    meanx = sum(xs) / len(xs)
    meany = sum(ys) / len(ys)

    a = covariance(xs, ys) / variance(xs)
    b = meany - (a * meanx)
    return (a, b)