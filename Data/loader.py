import pandas as pd
from pathlib import Path
# .\venv\Scripts\Activate.ps1


def load_dataset(file_path): # create def func for loading dataset using pathlib and panda 

    file_path = Path(file_path) # file_path

    file_extension = file_path.suffix.lower() # turn copy path to lowercase

    if file_extension == ".csv": #if lower case .csv work
        df = pd.read_csv(file_path) #read what is in the file

    elif file_extension in [".xlsx", ".xls"]: # else if it other exenstion like excel
        df = pd.read_excel(file_path) # read it too

    else: # anything else 
        raise ValueError("Unsupported file format. Use CSV or Excel.") # retun this ValueError 

    return df  #return our df