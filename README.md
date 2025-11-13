# LangChain RAG with Google Gemini

A Retrieval-Augmented Generation (RAG) implementation using LangChain and Google's Gemini AI. This project demonstrates how to build a question-answering system that retrieves relevant context from documents and generates answers using Google's Gemini model.

## Features

- Document loading and text splitting
- Vector embeddings using Google Generative AI
- FAISS vector store for efficient similarity search
- Retrieval-Augmented Generation (RAG) chain
- Source document citation for answers

## Dependencies

### Python Packages

The following Python packages are required:

- `langchain==0.3.11` - Core LangChain framework
- `langchain-community==0.3.11` - Community integrations (document loaders, vector stores)
- `langchain-google-genai==2.1.0` - Google Gemini integration for embeddings and chat
- `langchain-text-splitters==0.3.0` - Text splitting utilities
- `faiss-cpu==1.7.4` - FAISS vector database (CPU version)
- `tiktoken==0.7.0` - Token counting utility

### System Requirements

- Python 3.10 or higher
- Google Gemini API key
- Google Cloud service account credentials (JSON file)
- Build tools (for installing some dependencies)

## Installation

### 1. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install langchain==0.3.11 \
            langchain-community==0.3.11 \
            langchain-google-genai==2.1.0 \
            langchain-text-splitters==0.3.0 \
            faiss-cpu==1.7.4 \
            tiktoken==0.7.0
```

Alternatively, create a `requirements.txt` file with the following content:

```
langchain==0.3.11
langchain-community==0.3.11
langchain-google-genai==2.1.0
langchain-text-splitters==0.3.0
faiss-cpu==1.7.4
tiktoken==0.7.0
```

Then install with:

```bash
pip install -r requirements.txt
```

### 3. Set Up Google Gemini API Key

Get your API key from [Google AI Studio](https://makersuite.google.com/app/apikey) and set it as an environment variable:

```bash
export GEMINI_API_KEY="your-api-key-here"
```

For Windows (PowerShell):
```powershell
$env:GEMINI_API_KEY="your-api-key-here"
```

For Windows (Command Prompt):
```cmd
set GEMINI_API_KEY=your-api-key-here
```

### 4. Set Up Google Cloud Service Account Credentials

This project requires Google Cloud service account credentials for authentication. Follow these steps:

#### Step 1: Create a Service Account

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Select your project (or create a new one)
3. Navigate to **IAM & Admin** > **Service Accounts**
4. Click **Create Service Account**
5. Fill in the service account details and click **Create and Continue**
6. Grant the necessary roles (e.g., **Vertex AI User** or **AI Platform User**)
7. Click **Done**

#### Step 2: Create and Download JSON Key

1. Click on the created service account
2. Go to the **Keys** tab
3. Click **Add Key** > **Create new key**
4. Select **JSON** format
5. Click **Create** - this will download a JSON file to your computer

#### Step 3: Set Up the Credentials File

1. Place the downloaded JSON file in your project directory
2. Set the `GOOGLE_APPLICATION_CREDENTIALS` environment variable to point to this file:

**On Linux/macOS:**
```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account-key.json"
```

**On Windows (PowerShell):**
```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your\service-account-key.json"
```

**On Windows (Command Prompt):**
```cmd
set GOOGLE_APPLICATION_CREDENTIALS=C:\path\to\your\service-account-key.json
```

**Note:** Make sure to use the absolute path to the JSON file. If you place it in the project directory, you can use:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="$(pwd)/your-service-account-key.json"
```

#### Step 4: Enable Required APIs

Ensure the following APIs are enabled in your Google Cloud project:
- **Generative Language API** (for Gemini)
- **Vertex AI API** (if using Vertex AI features)

You can enable them in the [API Library](https://console.cloud.google.com/apis/library) section of Google Cloud Console.

## Usage

### Basic Usage

1. Ensure your `healthcare_article.txt` file is in the project directory (or modify the path in `run_rag_gemini.py`)

2. Run the script:

```bash
python run_rag_gemini.py
```

The script will:
- Load the document from `healthcare_article.txt`
- Split it into chunks of 1000 characters with 100 character overlap
- Create embeddings using Google's `embedding-001` model
- Build a FAISS vector store
- Create a RetrievalQA chain with Gemini 2.5 Flash Lite
- Answer the query: "What are the key benefits of AI in healthcare diagnostics?"
- Display the answer along with source documents

### Customizing the Query

Edit the `query` variable in `run_rag_gemini.py` (line 38) to ask different questions:

```python
query = "Your question here"
```

### Customizing Document Source

Change the document path in `run_rag_gemini.py` (line 17):

```python
loader = TextLoader("your-document.txt")
```

## Docker Deployment

The project includes a Dockerfile for containerized deployment.

### Building the Docker Image

```bash
docker build -t langchain-rag .
```

### Running the Container

Before running, ensure you have:
1. Your Google Cloud service account JSON file (e.g., `noted-tesla-478117-a6-1b47fdb4a91f.json`)
2. Your Gemini API key

```bash
docker run -e GEMINI_API_KEY="your-api-key-here" \
           -e GOOGLE_APPLICATION_CREDENTIALS="/app/noted-tesla-478117-a6-1b47fdb4a91f.json" \
           langchain-rag
```

**Note:** The Dockerfile expects a service account JSON file to be copied into the image. Make sure your JSON file is named correctly and placed in the project directory before building the Docker image. Update the Dockerfile if your JSON file has a different name.

## Project Structure

```
langchain-rag/
├── run_rag_gemini.py          # Main RAG implementation using Gemini
├── _dontuse_run_rag.py        # Deprecated OpenAI version (for reference)
├── healthcare_article.txt     # Sample document for RAG
├── Dockerfile                 # Docker configuration
├── README.md                  # This file
├── *.json                     # Google Cloud service account credentials (not committed)
└── venv/                      # Virtual environment (not committed)
```

**Important:** Add your service account JSON file to `.gitignore` to avoid committing credentials:
```
*.json
!package*.json
!tsconfig*.json
```

## How It Works

1. **Document Loading**: The `TextLoader` loads text from `healthcare_article.txt`
2. **Text Splitting**: `CharacterTextSplitter` divides the document into chunks (1000 chars, 100 char overlap)
3. **Embedding Generation**: Google Generative AI embeddings model creates vector representations
4. **Vector Store**: FAISS stores embeddings for fast similarity search
5. **Retrieval**: For each query, the system retrieves the top 3 most similar document chunks
6. **Generation**: Gemini 2.5 Flash Lite generates an answer based on retrieved context
7. **Response**: Returns the answer along with source document citations

## Configuration

### Adjusting Chunk Size

Modify the `CharacterTextSplitter` parameters in `run_rag_gemini.py`:

```python
splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
```

### Changing the Model

Update the model name in `run_rag_gemini.py`:

```python
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
```

Available models: `gemini-pro`, `gemini-2.5-flash-lite`, etc.

### Adjusting Retrieval Parameters

Modify the retriever configuration:

```python
retriever=vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}  # Number of documents to retrieve
)
```

## Troubleshooting

### API Key Issues

If you see `EnvironmentError: Set GEMINI_API_KEY environment variable`, ensure:
- The environment variable is set correctly
- The API key is valid and has proper permissions
- You've activated your virtual environment if using one

### Google Application Credentials Issues

If you encounter authentication errors related to Google Cloud:

1. **Verify the JSON file path:**
   ```bash
   echo $GOOGLE_APPLICATION_CREDENTIALS  # Linux/macOS
   echo %GOOGLE_APPLICATION_CREDENTIALS%  # Windows CMD
   ```

2. **Check file permissions:**
   - Ensure the JSON file is readable
   - On Linux/macOS: `chmod 644 your-service-account-key.json`

3. **Validate JSON format:**
   - Ensure the JSON file is valid and not corrupted
   - The file should contain `type`, `project_id`, `private_key`, etc.

4. **Verify service account permissions:**
   - Ensure the service account has the necessary roles enabled
   - Check that required APIs are enabled in Google Cloud Console

5. **Check environment variable:**
   - Use absolute paths, not relative paths
   - Ensure the variable is set in the same shell session where you run the script

### FAISS Installation Issues

If `faiss-cpu` fails to install, you may need:
- Build tools (on Linux: `build-essential`, on macOS: Xcode Command Line Tools)
- For GPU support, use `faiss-gpu` instead (requires CUDA)

### Import Errors

Ensure all dependencies are installed in the correct virtual environment:

```bash
pip list | grep langchain
```

## License

This is a learning project. Use as needed.

## References

- [LangChain Documentation](https://python.langchain.com/)
- [Google Generative AI](https://ai.google.dev/)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)

