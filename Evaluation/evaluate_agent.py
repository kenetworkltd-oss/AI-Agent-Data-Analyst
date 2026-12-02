
import sys # import sys to access Python's module search path
from pathlib import Path # import Path to locate the project root

sys.path.insert(0, str(Path(__file__).resolve().parent.parent)) # add the project root to Python's module search path


# This file evaluates the accuracy and performance of the AI Data Analyst Agent.
import re # import re to normalize numbers before comparing evaluation results
import pandas as pd # import pandas to load and analyse the evaluation dataset

from Agent.graph import agent_graph # import the compiled LangGraph workflow
from Data.loader import load_dataset # import the dataset loading function
from Data.processor import process_dataset # import the dataset preparation function
from langchain_core.messages import HumanMessage # import HumanMessage to pass evaluation questions


def evaluate_agent(): # created evaluate_agent def func to evaluate the agent

    file_path = "data/sample.csv" # define the path to the evaluation dataset

    df = load_dataset(file_path) # load the evaluation dataset

    processed_df = process_dataset(df) # prepare the evaluation dataset

    evaluation_cases = [ # define questions and expected answers for evaluation

        {
            "question": "How many rows are in the dataset?",
            "expected": "6"
        },
        {
            "question": "Which department has the highest average salary?",
            "expected": "Finance"
        },
        {
            "question": "What is the average salary in the dataset?",
            "expected": "60833.33"
        }
    ]

    evaluation_results = [] # store the results of each evaluation case

    for case in evaluation_cases: # loop through each evaluation question

        result = agent_graph.invoke( # execute the agent with the evaluation question
            {
                "messages": [HumanMessage(content=case["question"])],
                "dataframe": processed_df,
                "dataset_info": {
                    "shape": processed_df.shape,
                    "columns": processed_df.columns.tolist()
                },
                "analysis_results": {},
                "chart_path": "",
                "error": None
            },
            context={"dataframe": processed_df}
        )

        response = result["messages"][-1].content # retrieve the agent's final response

        normalized_response = re.sub(r"[$,\s]", "", response.lower()) # remove currency symbols, commas and spaces from the response
        normalized_expected = re.sub(r"[$,\s]", "", case["expected"].lower()) # normalize the expected answer

        passed = normalized_expected in normalized_response # compare the normalized expected answer with the agent response

        evaluation_results.append({ # store the evaluation result
            "question": case["question"],
            "expected": case["expected"],
            "response": response,
            "passed": passed
        })

        print("\nQuestion:", case["question"])
        print("Expected:", case["expected"])
        print("Agent response:", response)
        print("Evaluation:", "PASS" if passed else "FAIL")

    results_df = pd.DataFrame(evaluation_results) # convert evaluation results into a dataframe

    accuracy = results_df["passed"].mean() * 100 # calculate the overall evaluation accuracy

    print("\nEvaluation Summary")
    print(results_df[["question", "passed"]])
    print(f"\nAgent Evaluation Accuracy: {accuracy:.2f}%")

    results_df.to_csv("Evaluation/evaluation_results.csv", index=False) # save the evaluation results as a CSV file


if __name__ == "__main__": # check if this file is being run directly
    evaluate_agent()