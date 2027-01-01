import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def overview(df):
    return pd.DataFrame({
        "Value":{
        "Row" : df.shape[0],
        "Column" : df.shape[1],
        "Duplicate Rows" : df.duplicated().sum()
    }
    })

def get_statistics(df):
    return df.describe()

def categorical_summary(df):
    result = {}

    for col in df.select_dtypes(include= "object").columns:
        top_value = df[col].value_counts().index[0]
        top_count = df[col].value_counts().iloc[0]

        result[col] = {"Top value": top_value, "Top_count": top_count}

    return pd.DataFrame(result).T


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

def find_outlier(df):
    result = {}
    for col in df.select_dtypes(include = "number" ).columns:

        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3-q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        outlier = df[(df[col] < lower) | (df[col] > upper)]
        count = len(outlier)

        result[col] = count

    return pd.DataFrame({"Outlier_count" : result})



def wrun(path):
    df = load_data(path)
    print(overview(df))
    print(get_statistics(df))
    print(categorical_summary(df))
    print(column_info(df))
    print(missing_values(df))
    print(find_outlier(df))


wrun("eCommerce-dataset.csv")


