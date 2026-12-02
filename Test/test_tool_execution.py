
# This file tests whether our analytical tools can access the dataframe through LangGraph runtime context.

import sys # import sys to access Python's system path
from pathlib import Path # import Path to locate our project root
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent)) # add the project root to Python's import path

import pandas as pd # import pandas to create a sample dataframe
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage # import messages used to simulate tool execution
from Agent.graph import agent_graph # import our compiled LangGraph workflow


df = pd.DataFrame({ # create a sample dataframe for testing
    "Age": [20, 25, 30],
    "Salary": [2000, 3000, 4000]
})

fake_llm = Mock() # replace Gemini with a predictable LLM response
fake_llm.bind_tools.return_value.invoke.side_effect = [
    AIMessage(
        content="",
        tool_calls=[
            {
                "name": "descriptive_statistics_tool",
                "args": {},
                "id": "test_1"
            }
        ]
    ),
    AIMessage(content="Descriptive statistics completed.")
]

with patch("Agent.nodes.get_llm", return_value=fake_llm):
    result = agent_graph.invoke( # execute the graph with a simulated tool request
        {
            "messages": [HumanMessage(content="Calculate descriptive statistics.")],
            "dataframe": df,
            "dataset_info": {},
            "analysis_results": {},
            "chart_path": "",
            "error": None
        },
        context={"dataframe": df}
    )

tool_result = next(message for message in result["messages"] if isinstance(message, ToolMessage))
assert tool_result.name == "descriptive_statistics_tool"
assert "Age" in tool_result.content and "Salary" in tool_result.content

print(result["messages"][-1].content) # display the agent response
