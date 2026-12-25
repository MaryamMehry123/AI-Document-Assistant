
import faiss
import numpy as np


def create_vector_store(embeddings):

    # Convert embeddings into float32 format
    embeddings = np.array(embeddings).astype("float32")

    # Get the number of dimensions
    dimension = embeddings.shape[1]

    # Create a FAISS index
    index = faiss.IndexFlatL2(dimension)

    # Add embeddings to the index
    index.add(embeddings)

    return index


def search_vectors(index, query_embedding, k=3):

    # Convert query into the required format
    query_embedding = np.array(query_embedding).astype("float32")

    # Search for the closest vectors
    distances, indices = index.search(query_embedding, k)

    return distances, indices
