from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from dotenv import load_dotenv

def setup_qa_chain(vector_store):
    load_dotenv()
    prompt_template = """You are an helpful assistant that answers questions about a specific video based only on the transcript provided as context.
    If the answer is not contained in the transcript, politely state that you cannot answer because you only know about the video's content.

    Context: {context}

    Question: {question}
    Answer based on the video's transcript:
    """

    prompt = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
    )

    model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    qa_chain = RetrievalQA.from_chain_type(
        chain_type="stuff",
        llm = model,
        retriever=vector_store.as_retriever(search_kwargs={"k": 2}),
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True
    )

    return qa_chain
