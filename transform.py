import pandas as pd

def transform_data(df):
    # Select useful columns
    df = df[["Date", "AveragePrice", "Total Volume", "type", "region"]]

    # Rename columns
    df = df.rename(columns={
        "Date": "date",
        "AveragePrice": "price",
        "Total Volume": "total_volume",
        "type": "type",
        "region": "region"
    })

    # Convert date column
    df["date"] = pd.to_datetime(df["date"])

    return df


if __name__ == "__main__":
    from extract import extract_data

    raw_data = extract_data()
    df = transform_data(raw_data)

    print(df.head())