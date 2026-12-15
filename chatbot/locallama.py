from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
from dotenv import load_dotenv

load_dotenv()  # loads LANGSMITH_API_KEY, LANGSMITH_PROJECT, LANGSMITH_TRACING

## Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user queries"),
        ("user", "Question:{question}")
    ]
)

## Streamlit
st.title("Langchain Demo With Qwen3.5 (Ollama)")
input_text = st.text_input("Search the topic u want")

# Local Ollama model
llm = ChatOllama(model="qwen3.5:4b", reasoning=False)
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))