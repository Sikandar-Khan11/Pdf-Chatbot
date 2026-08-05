# 📄 PDF Chatbot

An AI-powered PDF Chatbot built with **Python**, **Streamlit**, and **Google Gemini AI**. Users can upload PDF documents, ask questions in natural language, and receive accurate answers based on the content of the uploaded files.

## 🚀 Features

- 📂 Upload one or multiple PDF files
- 💬 Ask questions about PDF content
- 🤖 AI-powered responses using Google Gemini
- 📑 Extract and process PDF text
- ⚡ Interactive Streamlit interface
- 🔍 Context-aware question answering

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- LangChain
- FAISS (Vector Database)
- PyPDF2
- python-dotenv

## 📂 Project Structure

```
PDF-Chatbot/
├── app.py
├── requirements.txt
├── .env
├── README.md
├── utils/
├── data/
└── assets/
```

## ⚙️ Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
```

Run the application:

```bash
streamlit run app.py
```

## 📌 Usage

1. Upload a PDF file.
2. Wait for the documents to be processed.
3. Ask questions related to the uploaded PDF.
4. Receive AI-generated answers instantly.

## 👨‍💻 Author

**Sikandar Khan**