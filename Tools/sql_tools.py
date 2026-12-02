# We'll use DuckDB by installing it then import, to allow the agent to query datasets using SQL. This is useful for filtering, grouping, aggregating and analysing large datasets.
# this file integrate duckdb so each dataset/df can be registered, loaded and queried using SQL. It provides a function to execute SQL queries on pandas DataFrames.

import duckdb # the duckdb
import pandas as pd # the panda 


def execute_sql_query(df, query):  # created the def func recipes that allow sql query on df/dataset using (df, query) as param

    if not isinstance(df, pd.DataFrame): # enusrre datatset/df are dataframe
        raise TypeError("Input must be a pandas DataFrame.") # show this typeerro if not in panda dataframe 

    if df.empty: # if df/dataset od empty too        
        raise ValueError("Dataset is empty.") # show this value error dataset is empty 

    if not isinstance(query, str) or not query.strip(): # if query is blank, whitespace or not string/str
        raise ValueError("SQL query cannot be empty.") # show this value error

    connection = duckdb.connect(database=":memory:") #if all good, connect to duckdb , wrapped inside a var called connectiom

    try: 
        connection.register("dataset", df) #register the connected database on the df/dataset 

        result = connection.execute(query).fetchdf() #using .fetchdf() to get result on executed query

        return result  # return the SQL query result

    finally:
        connection.close() #close executor database

# LangChain tool integration: This section defines a LangChain tool that allows the agent to execute SQL queries on the active dataset. The tool retrieves the active dataframe from the LangGraph runtime context and executes the provided SQL query using the existing function. The results are returned as a list of dictionaries, which can be easily processed by the agent.

from langchain_core.tools import tool # import tool decorator to convert our python function into a LangChain tool
from langgraph.prebuilt import ToolRuntime # import ToolRuntime to access shared resources passed through LangGraph
from Agent.state import AgentContext # import AgentContext to access the active dataset


@tool # convert this python function into a LangChain tool
def sql_query_tool(query: str, runtime: ToolRuntime[AgentContext]): # created a tool function to execute SQL queries on the active dataset
    """Execute SQL queries on the dataset currently loaded in the agent. Use the table name dataset."""

    df = runtime.context["dataframe"] # retrieve the active dataframe from the LangGraph runtime context

    result = execute_sql_query(df, query) # execute the SQL query using the existing function

    return result.to_dict(orient="records") # return the SQL results as a list of dictionaries