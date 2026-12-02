#  This file will be used to load, process, and validate datasets. It imports the necessary functions from the Data folder and provides a (unified interface) for dataset operations.

from pathlib import Path # Import Path from pathlib coz all modulues use pathlib

from Data.loader import load_dataset # Import the load_dataset func recipe from the Data .loader file as a module
from Data.processor import process_dataset # Import the process_dataset func recipe from the Data folder .processor file as a module
from Data.validator import validate_dataset # Import the validate_dataset func recipe from the Data folder .validator file as a module


#loader.py
def load_data(file_path: str): # def fun to load data using the file_path as a parameter

    file_path = Path(file_path) # use file_path as file_path

    df = load_dataset(file_path) # our retuned func load_dataset come here using file path

    return { "dataframe": df,"shape": df.shape, "columns": df.columns.tolist()} # return dict list of dataframe, shape, and columns names

#processor.py
def prepare_data(df):

    processed_df = process_dataset(df)

    return { "dataframe": processed_df, "shape": processed_df.shape, "columns": processed_df.columns.tolist()} # return the  processed dict list of dataframe, shape, and columns names

#validator.py
def validate_data(df):

    validation_results = validate_dataset(df) #bring the validate_dataset func from the Data folder .validator file as a module 

    return validation_results # return exactly what the validate_dataset func return    
