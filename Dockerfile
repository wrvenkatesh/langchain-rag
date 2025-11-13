FROM python:3.10-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /app

# change the name of the json file to the one you have
COPY noted-tesla-478117-a6-1b47fdb4a91f.json ./noted-tesla-478117-a6-1b47fdb4a91f.json

RUN apt-get update && apt-get install -y \
    build-essential git curl \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip \
    && pip install \
        langchain==0.3.11 \
        langchain-community==0.3.11 \
        langchain-google-genai==2.1.0 \
        langchain-text-splitters==0.3.0 \
        faiss-cpu==1.7.4 \
        openai==1.58.1 \
        tiktoken==0.7.0

COPY . .

# change the name of the json file to the one you have
ENV GOOGLE_APPLICATION_CREDENTIALS=/app/noted-tesla-478117-a6-1b47fdb4a91f.json
CMD ["python", "run_rag_gemini.py"]
