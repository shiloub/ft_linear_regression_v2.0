import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from load_csv import load

def predict(x, theta0, theta1):
    return (theta0 + (theta1*x))

def affine(x, a, b):
    y = a*x+b
    return y


def draw_line(startx, endx, a, b):
    """Dessine la droite d'equation f(x) = ax + b depuis l'abcisse startx jusqua l'abcisse endx"""
    xs = [startx, endx]
    ys = [affine(startx, a, b), affine(endx, a, b)]
    plt.plot(xs, ys)

def draw_points(xs, ys):
    plt.scatter(xs, ys)
    plt.xlabel("x")
    plt.ylabel("y")

def derivate_J_en_a(x, y, a, b):
    derivate_number = (-2 * x * (y - a * x - b))
    return(derivate_number)

def derivate_J_en_b(x, y, a, b):
    derivate_number = (2 * a * x + 2 * b - 2 * y)
    return(derivate_number)

def scale(values):
    range = max(values) - min(values)
    new_values = [((value - min(values)) / range) for value in values]
    return new_values

def rescale_thetas(theta0, theta1, xs, ys):
    deltay = max(ys) - min(ys)
    deltax = max(xs) - min(xs)
    ratio = deltay/deltax
    rescaled_theta1 = ratio * theta1
    print(f"{ratio} * {theta1} = {rescaled_theta1}")
    rescaled_theta0 = (-1 * ((min(xs)*rescaled_theta1) - min(ys))) + theta0 * deltay
    return (rescaled_theta0, rescaled_theta1)

def regression(xs, ys, learning_rate=0.01, max_iterate=20000, show_regression=False, show_mode="manual"):
    scaled_xs = scale(xs)
    scaled_ys = scale(ys)
    a = 0
    b = 0
    stop_reason = "max_iterations"


    if (show_regression):
        fig, ax = plt.subplots()
        plt.ion()
    for i in range(max_iterate):
        if (show_regression):
            ax.clear()
            draw_points(scaled_xs, scaled_ys)
            draw_line(min(scaled_xs), max(scaled_xs), a, b)
            plt.show()
        total_derivates_b = 0
        total_derivates_a = 0
        for (x, y) in zip(scaled_xs, scaled_ys):
            total_derivates_b += derivate_J_en_b(x, y, a, b)
            total_derivates_a += derivate_J_en_a(x, y, a, b)
        mean_derivates_b = total_derivates_b / len(scaled_xs)
        mean_derivates_a = total_derivates_a / len(scaled_xs)
        a += (mean_derivates_a * (0 - learning_rate))
        b += (mean_derivates_b * (0 - learning_rate))
        if (mean_derivates_a < 0.0001 and mean_derivates_a > -0.0001 and mean_derivates_b < 0.0001 and mean_derivates_b > -0.0001):
            stop_reason = "regression almost perfect"
            break
        if (show_regression and show_mode == "manual"):
            input("enter to continue")
        elif (show_regression and show_mode == "auto"):
            plt.pause(0.001)
    print(f"Regression is over. Stop reason: {stop_reason}")
    if (show_regression):
        plt.ioff
        draw_points(scaled_xs, scaled_ys)
        draw_line(min(scaled_xs), max(scaled_xs), a, b)
        plt.show()
    theta0, theta1 = rescale_thetas(b, a, xs, ys)
    return (theta0, theta1)
    
def main():
    datas = load("data.csv")

    a = b = 0
    show_regression = False
    theta0, theta1 = regression(datas["km"], datas["price"], 0.1, 200000, show_regression=show_regression, show_mode="auto")
    print(f"apres regression:\ntheta0 = {theta0}\ntheta1 = {theta1}")
    if show_regression == False:
        show_result = input("Plot result of the regression? [y/n]")
        if show_result in ["y", "Y", "YES", "yes"]:
            draw_points(datas["km"], datas["price"])
            draw_line(min(datas["km"]), max(datas["km"]), theta1, theta0)
            plt.show()

    file = open(file="thetas.csv", mode="w")
    file.write(f"name,value\ntheta0,{theta0}\ntheta1,{theta1}")
    return

if __name__ == "__main__":
    main()