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

def main():
    thetas_df = pd.read_csv("./thetas.csv", sep=",", index_col=0, header=0)
    thetas_dict = thetas_df.to_dict(orient="index")
    theta0 = thetas_dict["theta0"]["value"]
    theta1 = thetas_dict["theta1"]["value"]
    print(f"theta0: {theta0}, theta1: {theta1}")

    try:
        mileage = int(input("Please enter a mileage: "))
    except Exception as e:
        print(f"Error getting the milleage: {e}")
    
    if type(mileage) is not int:
        print(f"error: {type(mileage)}")

    datas = load("data.csv")
    print(datas)
    a, b = f(datas["km"], datas["price"])
    print("ma fonction optimisée par le calcul: ")
    print(f"f(x) = {a}x + {b}")

    print("ma fonction optimisée par regression: ")
    print(f"f(x) = {theta1}x + {theta0}")

    for mileage in [10, 1000, 20000, 30000, 50000, 100000]:
        print(f"mileage: {mileage}")
        estimated_price_reg = theta0 + theta1 * mileage
        print(f"Estimated_price by regression: {estimated_price_reg}")
        estimated_price_calc = b + a * mileage
        print(f"Estimated_price by calculation: {estimated_price_calc}")
        print(f"différence: {estimated_price_calc - estimated_price_reg}")

    print(f"erreur moyenne du modele: {precision(datas, theta0, theta1)}")
    print(f"erreur moyenne avec theta0 et theta1 optimisés: {precision(datas, b, a)}")



    return



if __name__ == "__main__":
    main()