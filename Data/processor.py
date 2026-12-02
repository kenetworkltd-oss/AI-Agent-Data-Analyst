import pandas as pd

# this file process the dataset by cleaning the column names and checking for empty datasets.

def process_dataset(df): # creating df func using the df as parameter

    if not isinstance(df, pd.DataFrame): # Checks that the input is a DataFrame and if not 
        raise TypeError("Input must be a pandas DataFrame.") # print this type error 

    if df.empty: # if df is empty, raise ValueError
        raise ValueError("Dataset is empty.") #print this value error (Rejects empty datasets.)

    processed_df = df.copy() # save the df as processed_df to not change the original df

    processed_df.columns = ( # process all it columns
        processed_df.columns #
        .str.strip() #remove whitespaces
        .str.lower() # change all values to lowecase
        .str.replace(" ", "_") # replace any spaces with underscores
    )

    return processed_df # return our processed_df