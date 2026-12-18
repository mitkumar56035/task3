from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch
client = MongoClient("mongodb+srv://mit:@genai.oqvz7ln.mongodb.net/?appName=genai",tlsAllowInvalidCertificates=True)

api_key=""
embedding = OpenAIEmbeddings(api_key=api_key)

db=client["LDRPRag"]
collection =db["textDoc"]

vector_store=MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embedding,
    index_name="Mitkumar_index"
)
query ="what is the project about?"
ans=vector_store.similarity_search(query=query,k=3)
print(ans)
context="".join(doc.page_content for doc in ans)
print("context",context)

prompt=f"""answer based on following context only.
if answer is  not found in  the context say you don't know.
context:{context}
question:{query}
"""
llm = ChatOpenAI(
    api_key= api_key,
    model="gpt-4.1-mini"
    )


response = llm.invoke(prompt)
print("answer",response.content)