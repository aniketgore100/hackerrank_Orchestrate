from langchain_openai import OpenAIEmbeddings
from config.settings import settings

# def get_embeddings():
#     return OpenAIEmbeddings(
#         model="text-embedding-3-small",
#         api_key=settings.OPENAI_API_KEY
#     )

from langchain_community.embeddings import HuggingFaceEmbeddings

def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )