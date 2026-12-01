import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from load_csv import load
from utils import f
import math

def predict(x, a, b):
    y = a * x + b
    return y

def visualise(datas: pd.DataFrame, a, b):
    point_1 = (0, predict(0, a, b))
    point_2 = (max(datas["km"]), predict(max(datas["km"]), a, b))
    plt.scatter(datas["km"], datas["price"])
    plt.xlabel("Km")
    plt.ylabel("Price")
    plt.plot([point_1[0], point_2[0]], [point_1[1], point_2[1]])
    plt.show()

def precision(datas: pd.DataFrame, theta0, theta1):
    total_diff = 0
    for km, price in zip(datas['km'], datas["price"]):
        total_diff += math.fabs(price - predict(km, theta1, theta0))
    mean_diff = total_diff/len(datas["km"])
    return mean_diff

def precision_quality(xs, ys, theta0, theta1):
    ## SSE: sum of squared explaned
    x_bar = xs.mean()
    y_bar = ys.mean()
    sse = 0
    ssr = 0
    sst = 0

    for xi, yi in zip(xs, ys):
        sse += (predict(xi, theta1, theta0) - y_bar) ** 2
        ssr += (yi - predict(xi, theta1, theta0)) ** 2
        sst += (yi - y_bar) ** 2
    
    print(f"sse = {sse}")
    print(f"ssr = {ssr}")
    print(f"sst = {sst}")
    print(f"sst de controle: sse + ssr = {sse + ssr}")


def main():
    thetas_df = pd.read_csv("./thetas.csv", sep=",", index_col=0, header=0)
    thetas_dict = thetas_df.to_dict(orient="index")
    theta0 = thetas_dict["theta0"]["value"]
    theta1 = thetas_dict["theta1"]["value"]
    print(f"theta0: {theta0}, theta1: {theta1}")


    datas = load("data.csv")
    a, b = f(datas["km"], datas["price"])
    print("ma fonction optimisée par le calcul: ")
    print(f"f(x) = {a}x + {b}")

    print("ma fonction optimisée par regression: ")
    print(f"f(x) = {theta1}x + {theta0}")

    precision_quality(datas["km"], datas["price"], theta0, theta1)

    return



if __name__ == "__main__":
    main()