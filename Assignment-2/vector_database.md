# Assignment 2 – Problem 3: Vector Databases

## 1. Introduction

A vector database is a type of database that stores and searches numerical representations of data called vectors or embeddings.

These embeddings represent the meaning or features of information such as text, images, and documents.

Unlike traditional databases that mainly retrieve information using exact matches, vector databases can retrieve information based on semantic similarity.

## 2. How Vector Databases Work

The working process involves the following steps:

1. **Embedding Generation:** An embedding model converts text or other data into numerical vectors.
2. **Vector Storage:** The generated vectors are stored in a vector database along with their original information and metadata.
3. **Query Processing:** The user's search query is converted into a vector using the same embedding model.
4. **Similarity Search:** The database compares the query vector with stored vectors and identifies the most similar results.
5. **Result Retrieval:** The most relevant information is returned to the application.

Similarity can be measured using methods such as cosine similarity, dot product, and Euclidean distance.

## 3. Hypothetical Problem

**Scenario: AI-Based IT Support Chatbot**

Consider an organisation that receives many technical support questions related to Wi-Fi connectivity, password resets, printer issues, and computer troubleshooting.

Employees may ask questions using different words but have similar meanings.

For example:
- "My internet is not working."
- "Why can't I connect to Wi-Fi?"

A traditional keyword search may not always identify the same information for both questions.

A vector database can help retrieve relevant troubleshooting documents based on the semantic meaning of the questions.

## 4. Recommended Vector Database: ChromaDB

For this hypothetical application, I would choose ChromaDB.

Reasons for selecting ChromaDB:

- It is an open-source vector database.
- It supports local development and persistent storage.
- It can store document embeddings and retrieve similar information.
- It supports metadata filtering.
- It is suitable for building and testing AI applications.

## 5. Proposed Implementation

The proposed workflow would be:

1. Collect IT support documents and troubleshooting guides.
2. Convert the documents into embeddings using an embedding model.
3. Store the embeddings and related documents in ChromaDB.
4. Convert an employee's question into an embedding.
5. Search ChromaDB for similar documents.
6. Pass the retrieved information to an LLM to generate a helpful response.

## 6. Conclusion

Vector databases are useful for applications that require semantic search and retrieval of relevant information.

ChromaDB is a suitable choice for the proposed IT support chatbot because it supports local development, embedding storage, and similarity search. It provides a practical starting point for developing AI-powered applications.

## References

- Chroma Documentation: https://docs.trychroma.com/
- Pinecone Documentation: https://docs.pinecone.io/
