from fetch_transcript import get_youtube_transcript
from indexing import create_vector_store
from retrieval_qa_chain import setup_qa_chain

def generate_answer(video_url, question):
    # First the transcript will be loaded from the video
    print("Fetching the transcript of the video...")
    transcript_text = get_youtube_transcript(video_url)
    if not transcript_text:
        return "Error: Could not fetch the transcript of the video"
    
    # Need to load the transcript text into vector database and generate embedding and get the vector store
    print("Indexing/loading video...") 
    vector_store = create_vector_store(transcript_text, video_url)
    
    # Setup QA chain
    print("Setting up QA chain...")
    chain = setup_qa_chain(vector_store)

    # Get the answer
    print("Getting answer...")
    response = chain.invoke(question)

    answer = response["result"]
    # source_docs = response["source_documents"]

    # answer += "\n\n**Sources:**\n"
    # for i, doc in enumerate(source_docs):
    #     # Show a snippet of the source chunk
    #     answer += f"{i+1}. ...{doc.page_content[:100]}...\n"
    
    return answer


