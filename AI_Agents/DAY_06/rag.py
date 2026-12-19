from openai import OpenAI
from dotenv import load_dotenv
import os
from retriever import load_documents
from similarity import cosine_similarity
from test_embedding import create_embedding

documents=load_documents()

#Create embeddings for each document and store them in a list
document_embeddings={}
for filename,content in documents.items():
    document_embeddings[filename]=create_embedding(content)


# Load configuration from .env file
load_dotenv()

# Create a client that communicates with the OpenAI API
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("My AI Assistant")
print("="*40)


while True:
    user_input = input("\nYou : ")

    if user_input.lower()=="quit":
        print("Exiting the AI Assistant. Goodbye!")
        break
    
    question_embedding=create_embedding(user_input)

    #Caculate cosine similarity between the question embedding and each document embedding
    best_score = -1
    best_document = None
    for filename,embedding in document_embeddings.items():
        score = cosine_similarity(question_embedding, embedding)
        if score>best_score:
            best_score=score
            best_document=filename
    context = documents[best_document]
    
    prompt = f"""Answer the question based on the context below.\n\nContext: {context}\n\nQuestion: {user_input}"""

    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
             "role": "system",
             "content":"Only answer the question based on the context provided. If the question is not related to the context, respond with 'I don't know'."
             },
            {
             "role": "user",
              "content": prompt
             }
            
        ]
    )
    print("\n AI : ", response.choices[0].message.content)
