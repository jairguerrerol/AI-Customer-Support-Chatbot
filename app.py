import streamlit as st
import pandas as pd
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(
    api_key=api_key
)

# Page settings
st.set_page_config(
    page_title="AI Customer Support Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Customer Support Chatbot")
st.write("Upload a FAQ file and chat with an AI assistant.")

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Upload CSV
uploaded_file = st.file_uploader(
    "Upload FAQ CSV",
    type=["csv"]
)

knowledge_base = ""

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Knowledge Base Preview")
    st.dataframe(df)

    knowledge_base = "\n".join(
        [
            f"Question: {row['question']}\nAnswer: {row['answer']}"
            for _, row in df.iterrows()
        ]
    )

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask a question...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    if knowledge_base:

        prompt = f"""
        You are a professional customer support assistant.

        Use the following knowledge base to answer the customer.

        KNOWLEDGE BASE:
        {knowledge_base}

        CUSTOMER QUESTION:
        {user_input}

        Provide a helpful answer.
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        answer = response.text


    else:
        answer = "Please upload a FAQ CSV file first."

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)