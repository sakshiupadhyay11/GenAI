
from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint # type: ignore
#from langchain_community.chat_models import ChatHuggingFace
from dotenv import load_dotenv # type: ignore
import streamlit as st
load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id ="HuggingFaceH4/zephyr-7b-beta",
    task='summarization'
)

st.header('Reasearch Tool')
user_input=st.text_input('Enter your Prompt')

model=ChatHuggingFace(llm=llm)
if st.button('Summarize'):
    result =model.invoke(user_input)
    st.write(result.content) 
