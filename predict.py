import pandas as pd

def main():
    thetas_df = pd.read_csv("./thetas.csv", sep=",", index_col=0, header = 0)

    thetas_dict = thetas_df.to_dict(orient="index")
    print(thetas_dict)
    theta0 = thetas_dict["theta0"]["value"]
    theta1 = thetas_dict["theta1"]["value"]
    
    print(f"theta0 = {theta0}\ntheta1 = {theta1}")
    print(theta0 + theta1)
    try:
        mileage = int(input("Please enter a mileage: "))
    except Exception as e:
        print(f"Error getting the milleage: {e}")
    
    if type(mileage) is not int:
        print(f"error: {type(mileage)}")
    
    estimated_price = theta0 + theta1 * mileage
    print(f"Estimated_price: {estimated_price}")
    
    return

if __name__ == "__main__":
    main()