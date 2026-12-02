
# This file contains tools for performing basic data analysis on a pandas DataFrame. These tools can be used in a LangChain workflow to analyze datasets and extract useful insights.

import pandas as pd # we use panda to write out it EDA
from langchain_core.tools import tool # import tool decorator from langchain core to convert our python functions into tools that the LLM can call
from langgraph.prebuilt import ToolRuntime # import ToolRuntime to access shared resources passed through the LangGraph workflow
from Agent.state import AgentContext # import AgentContext to access the structure of our runtime context


def get_descriptive_statistics(df): # created def func using the df as parameter get_descriptive(df) , the recipe func that entails statistics .describe() df 

    if not isinstance(df, pd.DataFrame): # ensuring df/dataset are pandas DataFrame, if not raise TypeError
        raise TypeError("Input must be a pandas DataFrame.") # show this type error 

    if df.empty: # also if dataset are empty
        raise ValueError("Dataset is empty.") # show this valueError 

    return df.describe(include="all").to_dict() # return all the df/dataset statisitcs .descrbe() into a dictionary using .to_dict()


def get_correlation_matrix(df): # created def func using the df as parameter get_correlation_matrix (df) , the recipe func that entails correlation analysis .corr() on df 

    if not isinstance(df, pd.DataFrame): # ensuring df/dataset are pandas DataFrame, if not raise TypeError
        raise TypeError("Input must be a pandas DataFrame.") # show this type error

    numeric_df = df.select_dtypes(include="number") # select only the numeric columns from the df/dataset using .select_dtypes() and store it in numeric_df

    if numeric_df.shape[1] < 2: # if there are less than 2 numeric columns (at least 2 columns must containt intfloat dtypes )
        raise ValueError("At least two numeric columns are required.") # show this valueError 

    return numeric_df.corr().to_dict() # return the correlation matrix of the numeric columns using .corr() into a dictionary 


def get_column_summary(df, column): # created def func using the df, column as parameter get_columns_summary (df) , the recipe func that entails column analysis (basic panda inspection functions) on df 

    if column not in df.columns: # incase there is no any column in the df/dataset,
        raise ValueError(f"Column '{column}' does not exist.") # show this value error, that column is not exist

    return { # if all work, return all of these back
        "column": column, # list of column names 
        "data_type": str(df[column].dtype), # colum name with their datatypes
        "unique_values": int(df[column].nunique()),# show number of uniques values/ row in the columns
        "missing_values": int(df[column].isnull().sum()), # show any list of missing values in any of these columns 
        "value_counts": df[column].value_counts().head(10).to_dict() # show the top 10 values in the columns with their counts using .value_counts() and store it as a dictionary using .to_dict()
    }


@tool # convert this python function into a LangChain tool
def descriptive_statistics_tool(runtime: ToolRuntime[AgentContext]): # created a tool function to calculate descriptive statistics using the active dataset
    """Calculate descriptive statistics for the dataset currently loaded in the agent."""

    df = runtime.context["dataframe"] # retrieve the active dataframe from the LangGraph runtime context

    return get_descriptive_statistics(df) # call the existing descriptive statistics function and return its result


@tool # convert this python function into a LangChain tool
def correlation_matrix_tool(runtime: ToolRuntime[AgentContext]): # created a tool function to calculate correlations using the active dataset
    """Calculate correlations between numeric columns in the dataset currently loaded in the agent."""

    df = runtime.context["dataframe"] # retrieve the active dataframe from the LangGraph runtime context

    return get_correlation_matrix(df) # call the existing correlation matrix function and return its result


@tool # convert this python function into a LangChain tool
def column_summary_tool(column: str, runtime: ToolRuntime[AgentContext]): # created a tool function to summarize a selected column from the active dataset
    """Summarize a specified column in the dataset currently loaded in the agent."""

    df = runtime.context["dataframe"] # retrieve the active dataframe from the LangGraph runtime context

    return get_column_summary(df, column) # call the existing column summary function and return its result
