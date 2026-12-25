
import streamlit as st

from pdf_processor import extract_text
from text_chunker import split_text
from embeddings import create_embeddings, create_query_embedding
from vector_store import create_vector_store, search_vectors
from gemini_client import generate_answer


# Page configuration
st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📄",
    layout="centered"
)


# Initialize session state
if "index" not in st.session_state:
    st.session_state.index = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None


# Application heading
st.title("📄 AI Document Assistant")

st.write(
    "Upload a PDF document and ask questions "
    "about its content using AI."
)

st.divider()


# PDF upload section
st.subheader("1. Upload your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)


if uploaded_file is not None:

    if st.session_state.document_name != uploaded_file.name:

        st.session_state.index = None
        st.session_state.chunks = None
        st.session_state.document_name = None

    if st.button("Process Document", type="primary"):

        try:
            with st.spinner("Processing your document..."):

                # Step 1: Extract text
                text = extract_text(uploaded_file)

                if not text.strip():
                    st.error("No readable text found in this PDF.")
                    st.stop()

                # Step 2: Split text into chunks
                chunks = split_text(text)

                # Step 3: Generate embeddings
                embeddings = create_embeddings(chunks)

                # Step 4: Create FAISS vector store
                index = create_vector_store(embeddings)

                # Save results in session state
                st.session_state.index = index
                st.session_state.chunks = chunks
                st.session_state.document_name = uploaded_file.name

            st.success("Document processed successfully!")

        except Exception as e:
            st.error(f"Error processing document: {e}")


# Question-answering section
if st.session_state.index is not None:

    st.divider()

    st.subheader("2. Ask Questions")

    st.info(f"Current document: {st.session_state.document_name}")

    question = st.text_input(
        "Enter your question:",
        placeholder="What is this document about?"
    )

    if st.button("Get Answer", type="primary"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:

            try:
                with st.spinner("Finding relevant information..."):

                    # Step 5: Create question embedding
                    query_embedding = create_query_embedding(question)

                    # Step 6: Search FAISS
                    k = min(3, len(st.session_state.chunks))

                    distances, indices = search_vectors(
                        st.session_state.index,
                        query_embedding,
                        k=k
                    )

                    # Retrieve relevant chunks
                    relevant_chunks = [
                        st.session_state.chunks[i]
                        for i in indices[0]
                        if 0 <= i < len(st.session_state.chunks)
                    ]

                    context = "\n\n".join(relevant_chunks)

                    # Step 7: Generate answer using Groq
                    answer = generate_answer(question, context)

                st.subheader("Answer")
                st.write(answer)

            except Exception as e:
                st.error(f"Error generating answer: {e}")


# Footer
st.divider()

st.caption("AI Document Assistant | Powered by FAISS, Sentence Transformers and Groq")
