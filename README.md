# AI Document Assistant 📄🤖

An AI-powered PDF chatbot that allows users to upload documents and ask questions about their content using natural language.

## 📌 About the Project

**AI Document Assistant** is a Python-based application that uses Retrieval-Augmented Generation (RAG) to help users interact with PDF documents more efficiently.

Instead of manually searching through lengthy documents, users can upload a PDF, ask questions, and receive AI-generated answers based on the document's content.

The application combines text extraction, text chunking, semantic embeddings, and Google's Gemini API to provide relevant and context-aware responses.

## ✨ Features

- **PDF Upload:** Upload PDF documents through an interactive interface.
- **Text Extraction:** Extract text from PDF files using PyPDF.
- **Text Chunking:** Divide extracted text into smaller chunks for efficient processing.
- **Semantic Embeddings:** Convert text into numerical vector representations using Sentence Transformers.
- **Semantic Search:** Retrieve relevant document content based on user questions.
- **AI-Powered Responses:** Generate natural-language answers using Google's Gemini API.
- **Interactive Interface:** A user-friendly interface built with Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Google Gemini API | AI-generated responses |
| NumPy | Numerical operations |
| python-dotenv | Environment variable management |

## ⚙️ How It Works

The application follows a Retrieval-Augmented Generation (RAG) workflow:

1. **Upload:** The user uploads a PDF document.
2. **Extract:** Text is extracted from the PDF.
3. **Chunk:** The extracted text is divided into smaller chunks.
4. **Embed:** Each chunk is converted into a vector embedding.
5. **Retrieve:** When a user asks a question, the system searches for the most relevant chunks.
6. **Generate:** The retrieved content is sent to the Gemini API to generate a relevant answer.
7. **Display:** The answer is presented through the Streamlit interface.

## 📂 Project Structure

```text
AI-Document-Assistant/
│
├── app.py
├── pdf_processor.py
├── text_chunker.py
├── embeddings.py
├── gemini_client.py
├── requirements.txt
├── .gitignore
│
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd AI-Document-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API

Create a `.env` file in the project directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Objectives

- Explore practical applications of Artificial Intelligence and Natural Language Processing.
- Understand the fundamentals of Retrieval-Augmented Generation (RAG).
- Implement semantic search using text embeddings.
- Integrate a Large Language Model (LLM) into a Python application.
- Build an interactive AI application using Streamlit.

## 🔮 Future Improvements

- Support for multiple PDF documents.
- Display source references for generated answers.
- Support for scanned PDFs using OCR.
- Improved document processing and retrieval.
- Conversation history and memory.

## 👩‍💻 Author

**Maryam Mehry**

Computer Science Student | AI & Software Development Enthusiast

---

*Developed as a hands-on project to explore AI-powered document processing, semantic search, and Large Language Model integration.*
