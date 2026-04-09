import pandas as pd

def extract_data():
    df = pd.read_csv("sales_data.csv")
    return df


if __name__ == "__main__":
    df = extract_data()
    print(df.head())