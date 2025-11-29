from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OpenAIEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv
import hashlib

def create_vector_store(text, video_url):
    load_dotenv()

    collection_name = hashlib.md5(video_url.encode()).hexdigest()
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    persistent_client = Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory="./ChromaDB"
    )

    if persistent_client._collection.count() > 0:
        print(f"Skipping the indexing as collection: {collection_name} already exist with {persistent_client._collection.count()} documents.")
        return persistent_client
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    chunks = text_splitter.split_text(text=text)

    vector_store = Chroma.from_texts(
        texts=chunks,
        collection_name=collection_name,
        embedding=embeddings,
        persist_directory="./ChromaDB"
    )    
    print(f"Indexed and persist the {len(chunks)} chunks for video {video_url}")

    return vector_store









