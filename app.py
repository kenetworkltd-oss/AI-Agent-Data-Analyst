
# Streamlit Application
# This file serves as the main entry point for the AI Data Analyst Agent Streamlit web application.

import json # import json to read chart data returned by the chart tool
import pandas as pd # import pandas to load and process datasets
import streamlit as st # import streamlit to build the web application interface
import plotly.io as pio # import plotly io to convert chart JSON into interactive figures

from Agent.graph import agent_graph # import the compiled LangGraph workflow
from Data.processor import process_dataset # import the function to prepare the dataset
from Data.validator import validate_dataset # import the function to validate the dataset
from langchain_core.messages import HumanMessage # import HumanMessage to represent user questions


st.set_page_config(page_title="AI Data Analyst Agent", page_icon="📊", layout="wide") # configure the streamlit page layout

st.title("AI Agent Data Analyst") # display the application title
st.write("Upload a dataset and ask questions to analyse your data.") # display a short application description


if "dataframe" not in st.session_state: # check if a dataset already exists in the current session
    st.session_state.dataframe = None # initialize the dataset as None

if "messages" not in st.session_state: # check if conversation history already exists
    st.session_state.messages = [] # initialize an empty conversation history


with st.sidebar: # create the sidebar for dataset upload
    st.header("Upload Dataset") # display the upload section heading

    uploaded_file = st.file_uploader( # create a file uploader for the dataset
        "Upload CSV or Excel file",
        type=["csv", "xlsx", "xls"]
    )

    if uploaded_file is not None: # check if the user has uploaded a dataset

        if uploaded_file.name.lower().endswith(".csv"): # check if the uploaded file is a CSV file
            df = pd.read_csv(uploaded_file) # read the CSV dataset
        else:
            df = pd.read_excel(uploaded_file) # read the Excel dataset

        processed_df = process_dataset(df) # prepare the dataset by standardizing column names
        validation_results = validate_dataset(processed_df) # validate the processed dataset

        if not validation_results["is_valid"]: # check if the dataset passes validation
            st.error("Dataset validation failed.") # display an error message
            st.session_state.dataframe = None # prevent the invalid dataset from being used
        else:
            st.session_state.dataframe = processed_df # store the processed dataset in the session
            st.session_state.messages = [] # reset conversation history for the new dataset
            st.success("Dataset uploaded successfully.") # display a successful upload message

    if st.session_state.dataframe is not None: # check if a dataset is available
        st.write("Dataset shape:", st.session_state.dataframe.shape) # display the number of rows and columns


if st.session_state.dataframe is not None: # check if a dataset has been uploaded

    st.subheader("Dataset Preview") # display the dataset preview heading
    st.dataframe(st.session_state.dataframe, use_container_width=True) # display the uploaded dataset

    st.subheader("Ask Your Data Analyst") # display the chat section heading

    for message in st.session_state.messages: # loop through the conversation history
        if message.type == "human": # check if the message came from the user
            with st.chat_message("user"): # display the user message
                st.write(message.content)

        elif message.type == "ai" and message.content: # check if the message came from the AI agent
            with st.chat_message("assistant"): # display the agent response
                st.write(message.content)

    user_question = st.chat_input("Ask a question about your dataset...") # collect the user's analytical question

    if user_question: # check if the user has submitted a question

        with st.chat_message("user"): # display the submitted question
            st.write(user_question)

        with st.chat_message("assistant"): # create the assistant response section

            with st.spinner("Analysing your dataset..."): # display a loading message while the agent works

                result = agent_graph.invoke( # execute the LangGraph workflow
                    {
                        "messages": st.session_state.messages + [
                            HumanMessage(content=user_question)
                        ], # pass the conversation history and new user question
                        "dataframe": st.session_state.dataframe, # pass the active dataset into the agent state
                        "dataset_info": { # pass the dataset metadata
                            "shape": st.session_state.dataframe.shape,
                            "columns": st.session_state.dataframe.columns.tolist()
                        },
                        "analysis_results": {}, # initialize analysis results
                        "chart_path": "", # initialize the chart path
                        "error": None # initialize the error state
                    },
                    context={"dataframe": st.session_state.dataframe} # pass the active dataset into the runtime context
                )

                st.session_state.messages = result["messages"] # save the updated conversation history

                for message in result["messages"]: # loop through the agent messages to find generated charts

                    if message.type == "tool": # check if the message contains a tool result
                        try:
                            chart_data = json.loads(message.content) # convert the tool result from JSON into a dictionary

                            if isinstance(chart_data, dict) and "data" in chart_data: # check if the result contains Plotly chart data
                                figure = pio.from_json(message.content) # convert the JSON result into a Plotly figure
                                st.plotly_chart(figure, use_container_width=True) # display the interactive chart

                        except (json.JSONDecodeError, TypeError, ValueError): # handle results that are not valid Plotly JSON
                            pass # skip non-chart tool results

                response = result["messages"][-1].content # retrieve the agent's final response
                st.write(response) # display the agent's answer

else:
    st.info("Upload a CSV or Excel dataset to get started.") # ask the user to upload a dataset
