import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent)) # add the parent directory to the system path to allow imports from the Agent module

from Agent.graph import agent_graph #we brought them back to this test file to test the graph workfow


result = agent_graph.invoke({ # store all the results here
    "messages": [], # messages
    "dataframe": None, # dataframe
    "dataset_info": {}, # dataset information
    "analysis_results": {}, # analysis results
    "chart_path": "", # path to the generated chart
    "error": None # error status
})

print(result) # show result 
print("LangGraph workflow executed successfully.") # confirm if working... print this message