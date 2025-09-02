from langchain.text_splitter import CharacterTextSplitter
import requests
from dotenv import load_dotenv
load_dotenv()

#sample document
document= """LangChain is a framework for developing applications powered by language models.
It enables applications that are context-aware, reasoning-aware, and agentic.
LangChain provides integrations with various LLM providers and tools like Hugging Face."""

doc="/home/my/Downloads/genai-principles.pdf"
#chunk document
text_splitter= CharacterTextSplitter(
    separator='\n',
    chunk_size=100,
    chunk_overlap=0
)
"""text_splitter= CharacterTextSplitter(
    separator=',',
    chunk_size=100,
    chunk_overlap=0
)"""

"""text_splitter= CharacterTextSplitter(
    separator=' ',
    chunk_size=30,
    chunk_overlap=0
)"""
"""
chunks=text_splitter.split_text(document)

print("document chunks : ")
for i ,chunk in enumerate(chunks):
    print(f"chunk {i+1} :  \n {chunk} \n")"""



#pip install python-dotenv