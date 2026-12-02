
# This file is part of the Agent module and contains functions related to processing user input. It imports the AgentState class from the Agent.state module to access the current state of the agent. The process_user_input function takes an instance of AgentState as an argument and returns a dictionary with an "error" key set to None, indicating that there are no errors in processing the user input.
# This file register all the nodes for the agent workflow

from Agent.state import AgentState #brought the state file in agent folder as modles
from Agent.llm import get_llm # import the LLM connection function to access our Gemini model
from Agent.prompts import SYSTEM_PROMPT # import the system prompt that defines the behaviour and rules of our AI agent
from Tools.analysis_tools import ( # import our analytical tools for the LLM to use
    descriptive_statistics_tool,
    correlation_matrix_tool,
    column_summary_tool,
)
from langchain_core.messages import SystemMessage # import SystemMessage to provide system instructions to our LLM

from Tools.sql_tools import sql_query_tool # import the DuckDB SQL query tool
    
from Tools.quality_tools import dataset_quality_tool # import the dataset quality inspection tool

from Tools.charts_tools import create_chart_tool # import the Plotly chart generation tool


def process_user_input(state: AgentState): # created process_user_input def func integrated with the agent state config function

    return {"error": None} # returns a dictionary with an "error" key set to None, indicating no errors in processing the user input


def call_llm(state: AgentState): # created call_llm def func to send user messages to our large language model

    llm = get_llm() # initialize our configured large language model

    # group our analytical tools together for the LLM
    tools = [
        descriptive_statistics_tool,
        correlation_matrix_tool,
        column_summary_tool,
        sql_query_tool,
        dataset_quality_tool,
        create_chart_tool
    ]

    llm_with_tools = llm.bind_tools(tools) # bind our analytical tools to the LLM so it can request their execution

    messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"] # combine our system instructions with the conversation history

    response = llm_with_tools.invoke(messages) # send the system prompt and conversation messages to the LLM and receive its response

    return {"messages": [response]} # return the LLM response and append it to the agent conversation history


