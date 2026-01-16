import streamlit as st
from langchain_openai.chat_models import ChatOpenAI
from langchain_groq import ChatGroq

st.title("ChatBot App")

llm_model = st.sidebar.selectbox("Choose Model",["Groq","openai"])
model = st.sidebar.text_input("Model name",placeholder="gpt-4o" if llm_model=="openai" else "llama-3.3-70b-versatile")
api_key = st.sidebar.text_input("API Key", type="password",placeholder="sk-")


def generate_response_openai(input_text,model,api_key):
    model = ChatOpenAI(model=model,temperature=0.7, api_key=api_key)
    st.info(model.invoke(input_text).content)

def generate_response_groq(input_text,model,api_key):
    model = ChatGroq(model = model, temperature=0.7, api_key=api_key)
    st.info(model.invoke(input_text).content)


with st.form("my_form"):
    text = st.text_area(
        "Enter text:",
        "What are the three key pieces of advice for learning how to code?",
    )
    submitted = st.form_submit_button("Submit")
    if submitted:
        if model=="openai":
            generate_response_openai(text,model,api_key)
        else:
            generate_response_groq(text,model,api_key)