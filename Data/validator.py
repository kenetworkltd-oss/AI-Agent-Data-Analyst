import pandas as pd

# this file validate the dataset by checking for empty datasets, missing values, duplicate rows, and empty columns.

def validate_dataset(df): # creating df func using the df as parameter

    if not isinstance(df, pd.DataFrame): # Checks that the input is a DataFrame and if not
        raise TypeError("Input must be a pandas DataFrame.") # print this type error

    if df.empty: # if df is empty, raise ValueError
        raise ValueError("Dataset is empty.") # print this value error (Rejects empty datasets. )

    validation_results = { # store all the results  here validation-reaults() return later
        "is_valid": True,  # check if the dataset is valid or not, default is True
        "row_count": len(df), # check the lenght of of the dataset/df
        "column_count": len(df.columns), # chekc the lenght of the columns in dataset/df
        "missing_values": df.isnull().sum().to_dict(), # check for any missing values in the dataset/df and store it as a dictionary
        "duplicate_rows": int(df.duplicated().sum()), # check for any duplicate and total it and store it as an integer
        "empty_columns": df.columns[df.isnull().all()].tolist()} # check if any empty/null columns in the dataset/df and store it as a list}

    if validation_results["empty_columns"]: # if validation results has empty columns
        validation_results["is_valid"] = False # change is_valid settings by default to false

    return validation_results # return the validation results. 