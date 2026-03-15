import streamlit as st
import pandas as pd
from analyzer import analyze_question
from llm_helper import generate_insight

st.set_page_config(page_title="AI Data Analyst Assistant")

st.title("AI Data Analyst Assistant")
st.write("Upload a dataset and ask questions about it.")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.warning("The uploaded CSV file is empty.")
        else:
            st.subheader("Dataset Preview")
            st.dataframe(df.head())

            rows, cols = df.shape

            st.subheader("Dataset Overview")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Rows", rows)

            with col2:
                st.metric("Columns", cols)

            st.subheader("Column Information")
            st.write(df.dtypes)

            st.subheader("Missing Values")
            st.write(df.isnull().sum())

            st.subheader("Basic Statistics")
            st.write(df.describe())
            
            
           
            user_input = st.text_input(
                "Ask a question about the dataset",
                placeholder="Example: What are the top 3 products by revenue?"
            )
            question = user_input
            
            st.subheader("Suggested Questions")
            suggested_questions = [
                "What are the top 3 products by revenue?",
                "Which category sold the most units?",
                "What is the average price?",
                "What is the total revenue?"
                ]
            
            cols = st.columns(len(suggested_questions))
            
            for i, q in enumerate(suggested_questions):
                if cols[i].button(q):
                    question = q

            if question:
                st.write("Question:", question)
                
                result = analyze_question(df, question)
                
                st.divider()
                
                st.subheader("Analysis Result")
                st.write(result)
                
                if isinstance(result, str):
                    st.write(result)
                else:
                    insight = generate_insight(question, result)
                    st.subheader("AI Insight")
                    st.write(insight) 

    except Exception as e:
        st.error(f"Error: {e}")