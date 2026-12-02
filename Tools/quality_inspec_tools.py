
# this file serve as to inspect dataset quality and identify data issues before analysis

import pandas as pd


def inspect_dataset(df):  # created inspect_dataset def func to inspect dataset quality

    if not isinstance(df, pd.DataFrame):  # ensure df is a pandas dataframe
        raise TypeError("Input must be a pandas DataFrame.") #if not show this type error

    if df.empty:  # ensure dataset is not empty
        raise ValueError("Dataset is empty.") # if it, show this value error 

    quality_report = { # all the qu

        "shape": df.shape,  # return number of rows and columns

        "columns": df.columns.tolist(),  # return column names

        "data_types": df.dtypes.astype(str).to_dict(),  # return data types

        "missing_values": df.isnull().sum().to_dict(),  # return missing values per column

        "missing_percentage": (
            (df.isnull().sum() / len(df)) * 100
        ).round(2).to_dict(),  # return missing percentage per column

        "duplicate_rows": int(df.duplicated().sum()),  # return total duplicate rows

        "empty_columns": df.columns[df.isnull().all()].tolist()  # return completely empty columns
    }

    return quality_report
