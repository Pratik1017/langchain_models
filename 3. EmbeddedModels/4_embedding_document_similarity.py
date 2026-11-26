from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

documents = [
    "Python is a popular programming language.",
    "It is widely used in Data Science, Machine Learning.",
    "Artificial Intelligence and Web Development."
]

query = "What are the applications of Python?"

embedding = OpenAIEmbeddings(model="text-embedding-3-small" , dimensions=6)

doc_embed = embedding.embed_documents(documents)

query_embed = embedding.embed_query(query)

similairty = cosine_similarity([query_embed] , doc_embed)

index , score = sorted(enumerate(similairty) , key=lambda x:x[1])[-1]

documents[index]
print(score)