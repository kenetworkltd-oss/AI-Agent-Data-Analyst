
# this file serve as to inspect dataset quality and identify data issues before analysis, all willbe stored in quality_report
import pandas as pd
from langchain_core.tools import tool # import tool decorator to convert our python function into a LangChain tool
from langgraph.prebuilt import ToolRuntime # import ToolRuntime to access shared resources passed through the LangGraph workflow
from Agent.state import AgentContext # import AgentContext to access the structure of our runtime context


def inspect_dataset(df):  # created inspect_dataset def func to inspect dataset quality

    if not isinstance(df, pd.DataFrame):  # ensure df is a pandas dataframe
        raise TypeError("Input must be a pandas DataFrame.") #if not show this type error

    if df.empty:  # ensure dataset is not empty
        raise ValueError("Dataset is empty.") # if it, show this value error 

    quality_report = { # all the quality report should entails  all these 

        "shape": df.shape,  # show number of rows and columns

        "columns": df.columns.tolist(),  #show column names

        "data_types": df.dtypes.astype(str).to_dict(),  #show data types as string in dictionary

        "missing_values": df.isnull().sum().to_dict(),  #show missing values per column

        "missing_percentage": ((df.isnull().sum() / len(df)) * 100 ).round(2).to_dict(),  # return missing percentage per column using missing value number divide by total lenght of df

        "duplicate_rows": int(df.duplicated().sum()),  # show total count of duplicate rows

        "empty_columns": df.columns[df.isnull().all()].tolist()  # show completely empty columns
    }

    return quality_report # return all vales inside quality_report


@tool # convert this python function into a LangChain tool
def dataset_quality_tool(runtime: ToolRuntime[AgentContext]): # created a tool function to inspect the quality of the active dataset
    """Inspect the dataset for missing values, duplicates, data types and empty columns."""

    df = runtime.context["dataframe"] # retrieve the active dataframe from the LangGraph runtime context

    return inspect_dataset(df) # call the existing dataset quality inspection function and return its result
