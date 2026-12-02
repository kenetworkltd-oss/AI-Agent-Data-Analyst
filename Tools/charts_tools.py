
# this file serve as to view charts, visuals using plotly coz it interractive for zooming, query visual, work well on stremlit production too 

import pandas as pd # import pandas to work with dataframe
import plotly.express as px # import plotly express to create charts

from langchain_core.tools import tool # import tool decorator to convert our python function into a LangChain tool
from langgraph.prebuilt import ToolRuntime # import ToolRuntime to access shared resources passed through the LangGraph workflow
from Agent.state import AgentContext # import AgentContext to access the structure of our runtime context

def create_chart(df, chart_type, x_column, y_column=None):  # created create_chart def func to entail dataset/df chart type,  x and y value-labels..

    if not isinstance(df, pd.DataFrame): # ensure df/dataset come in dataframe 
        raise TypeError("Input must be a pandas DataFrame.") # show this type error 

    if df.empty: # enusre df/dataset is not empty, if empty raise value error
        raise ValueError("Dataset is empty.") # show this value error,  Dataset it empty  

    if x_column not in df.columns: # if target colum as x lable not in df/dataset 
        raise ValueError(f"Column '{x_column}' does not exist.") # show this value error that it does not exist 

    if y_column is not None and y_column not in df.columns: # if target colum as y lable not in df/dataset 
        raise ValueError(f"Column '{y_column}' does not exist.") # show this value error that it does not exist 

    if chart_type == "bar": # 
        fig = px.bar(df, x=x_column, y=y_column) #

    elif chart_type == "line": # if chart type is line chart
        fig = px.line(df, x=x_column, y=y_column) # create line chart using x and y columns

    elif chart_type == "scatter": # if chart type is scatter chart
        if y_column is None: # scatter chart requires both x and y columns
            raise ValueError("Scatter charts require an x and y column.") # show this value error if y column is missing

        fig = px.scatter(df, x=x_column, y=y_column) # create scatter chart using x and y columns

    elif chart_type == "histogram": # if chart type is histogram
        fig = px.histogram(df, x=x_column) # create histogram using x column

    elif chart_type == "box": # if chart type is box chart
        fig = px.box(df, x=x_column, y=y_column) # create box chart using x and y columns

    else: # if chart type is not supported
        raise ValueError( # show this value error for unsupported chart type
            "Unsupported chart type. Choose bar, line, scatter, histogram or box."
        )

    return fig # return the created chart


@tool # convert this python function into a LangChain tool
def create_chart_tool(chart_type: str, x_column: str, runtime: ToolRuntime[AgentContext], y_column: str = None): # created a tool function to generate charts using the active dataset
    """Generate interactive Plotly charts from the dataset. Supported chart types are bar, line, scatter, histogram and box."""

    df = runtime.context["dataframe"] # retrieve the active dataframe from the LangGraph runtime context

    fig = create_chart(df, chart_type, x_column, y_column) # call the existing chart function to generate the requested chart

    return fig.to_json() # return the interactive chart as JSON