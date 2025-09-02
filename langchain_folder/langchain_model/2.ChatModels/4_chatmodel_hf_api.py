from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint # type: ignore
#from langchain_community.chat_models import ChatHuggingFace
from dotenv import load_dotenv # type: ignore

load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id ="HuggingFaceH4/zephyr-7b-beta",
    task='chat-completion'
)
model=ChatHuggingFace(llm=llm)
result=model.invoke('what is the capital of India')
print(result.content)     



"""from dotenv import load_dotenv # type: ignore

load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id ="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task='text-generation'
)
model=ChatHuggingFace(llm=llm)
result=model.invoke('what is the capital of India')
print(result.content)     """