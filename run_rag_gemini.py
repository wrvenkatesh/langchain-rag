# run_rag.py (updated for LangChain 0.1.20+)
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI

from langchain_community.vectorstores import FAISS
from langchain.chains import RetrievalQA
import os


def main():
    # Ensure GEMINI_API_KEY is set
    if not os.getenv("GEMINI_API_KEY"):
        raise EnvironmentError("Set GEMINI_API_KEY environment variable before running.")

    # 1. Load document
    loader = TextLoader("healthcare_article.txt")
    documents = loader.load()

    # 2. Split into chunks
    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    texts = splitter.split_documents(documents)

    # 3. Create embeddings and vector store
    #embeddings = OpenAIEmbeddings()
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    #vector = embeddings.embed_query("What are the key benefits of AI in healthcare diagnostics?")
    vectorstore = FAISS.from_documents(texts, embeddings)

    # 4. Build RetrievalQA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite"),
        retriever=vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 3}),
        return_source_documents=True
    )

    # 5. Ask a question
    query = "What are the key benefits of AI in healthcare diagnostics?"
    result = qa_chain({"query": query})

    print("\n=== ANSWER ===\n")
    print(result["result"])

    print("\n=== SOURCES ===\n")
    for doc in result.get("source_documents", []):
        print("---")
        print(doc.page_content[:400])


if __name__ == "__main__":
    main()
