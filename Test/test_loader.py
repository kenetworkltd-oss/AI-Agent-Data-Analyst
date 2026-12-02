# This file will be use to test any sort dataset loading, show it head and shape

from pathlib import Path

# From the Data folder and loader.py, turn the function into a module by importing load_dataset().
from Data.loader import load_dataset


# We use the path to Data/sample.csv in the load_dataset() parameter and store the result in df.
data_file = Path(__file__).resolve().parent / "Data" / "sample.csv"
df = load_dataset(data_file)

# Show the top 5 rows.
print(df.head())

# Show the shape: (rows, columns).
print(df.shape)