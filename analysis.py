import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def check_quality(df):
    print("Shape:", df.shape)
    print("\nDuplicate rows:", df.duplicated().sum())

def get_statistics(df):
    return df.describe()

def column_info(df):
    return pd.DataFrame({
        "dtype": df.dtypes,
        "unique": df.nunique()
    })

def missing_values(df):
    return pd.DataFrame({
        "Missing Count" : df.isnull().sum(),
        "Missing Percentage" : (df.isnull().mean() * 100).round(2)
    })


def wrun(path):
    df = load_data(path)
    check_quality(df)
    print(get_statistics(df))
    print(column_info(df))
    print(missing_values(df))

wrun("eCommerce-dataset.csv")


