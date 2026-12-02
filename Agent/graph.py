
from langgraph.graph import StateGraph, START, END # import StateGraph to build our agent workflow, START and END define the workflow entry and exit points
from langgraph.prebuilt import ToolNode, tools_condition # import ToolNode to execute tools and tools_condition to determine whether the LLM requested a tool
from Agent.state import AgentState, AgentContext # import our agent state and runtime context structures
from Agent.nodes import process_user_input, call_llm # import the functions that process user input and call our LLM
from Tools.analysis_tools import ( # import our analytical tools for the LLM to use
    descriptive_statistics_tool,
    correlation_matrix_tool,
    column_summary_tool
)
from Tools.sql_tools import sql_query_tool # import the DuckDB SQL query tool
from Tools.quality_tools import dataset_quality_tool # import the dataset quality inspection tool
from Tools.charts_tools import create_chart_tool # import the Plotly chart generation tool

# create the graph builder using our agent state and runtime context
graph_builder = StateGraph(AgentState, context_schema=AgentContext)

# group our analytical tools together
analysis_tools = [
    descriptive_statistics_tool,
    correlation_matrix_tool,
    column_summary_tool,
    sql_query_tool,
    dataset_quality_tool,
    create_chart_tool
]

# add our nodes to the graph
graph_builder.add_node("process_user_input", process_user_input)
graph_builder.add_node("call_llm", call_llm)
graph_builder.add_node("tools", ToolNode(analysis_tools))

# define the workflow starting point
graph_builder.add_edge(START, "process_user_input")
graph_builder.add_edge("process_user_input", "call_llm")

# determine whether the LLM requested a tool or has completed its response
graph_builder.add_conditional_edges(
    "call_llm",
    tools_condition
)

# return tool results to the LLM for further processing
graph_builder.add_edge("tools", "call_llm")

# compile the complete agent workflow
agent_graph = graph_builder.compile()
