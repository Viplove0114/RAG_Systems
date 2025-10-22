import streamlit as st
from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

def main():
    st.title("Document Question Answering System")
    st.write("Ask any question about your documents!")

    # Initialize the RAG system
    @st.cache_resource
    def initialize_rag():
        docs = load_all_documents("data/pdf")
        store = FaissVectorStore("faiss_store")
        store.build_from_documents(docs)
        store.load()
        return RAGSearch()

    rag_search = initialize_rag()

    # Query input
    query = st.text_input("Enter your question:")

    # Number of results slider
    top_k = st.slider("Number of relevant documents to consider", 1, 5, 3)

    # Search button
    if st.button("Search") and query:
        with st.spinner('Searching and generating answer...'):
            summary = rag_search.search_and_summarize(query, top_k=top_k)
            st.subheader("Answer:")
            st.write(summary)

if __name__ == "__main__":
    main()