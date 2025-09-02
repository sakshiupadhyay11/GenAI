from langchain.text_splitter import CharacterTextSplitter
from dotenv import load_dotenv
import fitz
import os 
load_dotenv()

pdf_path='/home/my/Downloads/genai-principles.pdf'
def extract_text_from_pdf(path):
    text=''
    with fitz.open(path) as doc:
        for page in doc:
            text+= page.get_text()
    return text
document=extract_text_from_pdf(pdf_path)

text_splitter= CharacterTextSplitter(
    separator='\n',
    chunk_size=100,
    chunk_overlap=0
)

doc_chunks=text_splitter.split_text(document)


print("document chunks")
for i,chunk in enumerate(doc_chunks):
    print(f'\nChunk {i+1}:\n {chunk}')