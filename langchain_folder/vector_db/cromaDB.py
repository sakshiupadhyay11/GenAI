import chromadb
client =chromadb.Client()
collection = client.create_collection('my_docs')
collection.add(
    documents=["Aspirin reduces pain and inflammation."],
    ids=['doc1']
    )

res=collection.query(
    query_texts=["What is aspirin used for?"],
    n_results=1
)
print(res["documents"])


#pip install chromadb