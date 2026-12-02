
# This is the main entry point for the AI agent data analysis application.

from Data.loader import load_dataset # import the load_dataset function from the Data.loader module
from Data.processor import process_dataset # import the process_dataset function from the Data.processor module
from Data.validator import validate_dataset # import the validate_dataset function from the Data.validator module
from Agent.graph import agent_graph # import the compiled LangGraph workflow from the Agent.graph module
from langchain_core.messages import HumanMessage # import HumanMessage to represent the user's input to the agent


def main():

    file_path = "data/sample.csv" # define the path to our dataset

    df = load_dataset(file_path) # load the dataset using our loader function

    processed_df = process_dataset(df) # prepare the dataset using our processor function

    validation_results = validate_dataset(processed_df) # validate the processed dataset

    if not validation_results["is_valid"]: # check if the dataset passes validation
        raise ValueError("Dataset validation failed.") # raise an error if the dataset fails validation

    print("Dataset loaded successfully.")
    print("Dataset shape:", processed_df.shape)
    print("Dataset columns:", processed_df.columns.tolist())

    user_question = input("\nAsk a question about your dataset: ") # collect the user's analytical question

    result = agent_graph.invoke( # execute the LangGraph workflow with the user's question and dataset
        {
            "messages": [HumanMessage(content=user_question)], # pass the user's question into the agent conversation history
            "dataframe": processed_df, # store the processed dataset in the agent state
            "dataset_info": { # store metadata about the loaded dataset
                "shape": processed_df.shape,
                "columns": processed_df.columns.tolist()
            },
            "analysis_results": {}, # initialize the analysis results as an empty dictionary
            "chart_path": "", # initialize the chart path as an empty string
            "error": None # initialize the error state as None
        },
        context={"dataframe": processed_df} # pass the active dataframe into the LangGraph runtime context
    )

    print("\nAgent response:")
    print(result["messages"][-1]) # display the agent's latest response


if __name__ == "__main__": # check if this script is being run directly (not imported as a module)
    main()
