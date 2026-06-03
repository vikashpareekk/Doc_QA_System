# Architecture

```text
                    ┌─────────────────┐
                    │      User       │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Django Frontend │
                    │  (Bootstrap UI) │
                    └────────┬────────┘
                             │
         ┌───────────────────┼───────────────────┐
         │                   │                   │
         ▼                   ▼                   ▼

 ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
 │ Upload File  │   │ Ask Question │   │ Chat History │
 └──────┬───────┘   └──────┬───────┘   └──────┬───────┘
        │                  │                  │
        ▼                  │                  ▼
 ┌──────────────┐          │         ┌────────────────┐
 │ Media Folder │          │         │ Django Database│
 └──────┬───────┘          │         └────────────────┘
        │                  │
        ▼                  ▼
 ┌──────────────────────────────────┐
 │ Document Processing Service      │
 └──────────────┬───────────────────┘
                │
                ▼
      ┌──────────────────────┐
      │ Text Extraction      │
      │ PDF/DOCX/TXT/CSV     │
      └──────────┬───────────┘
                 │
                 ▼
      ┌──────────────────────┐
      │ Text Chunking        │
      │ Recursive Splitter   │
      └──────────┬───────────┘
                 │
                 ▼
      ┌──────────────────────┐
      │ Nomic Embeddings     │
      │ (Ollama)             │
      └──────────┬───────────┘
                 │
                 ▼
      ┌──────────────────────┐
      │ Chroma Vector DB     │
      └──────────┬───────────┘
                 │
                 ▼
      ┌──────────────────────┐
      │ Retriever            │
      │ Similarity Search    │
      └──────────┬───────────┘
                 │
                 ▼
      ┌──────────────────────┐
      │ Gemma 3 (Ollama)     │
      │ LLM Generation       │
      └──────────┬───────────┘
                 │
                 ▼
      ┌──────────────────────┐
      │ Final Answer         │
      └──────────────────────┘
```

# Upload Flow

```text
User Uploads Document
          │
          ▼
Django Upload View
          │
          ▼
Document Saved in Media Folder
          │
          ▼
Text Extraction
(PDF/DOCX/TXT/CSV)
          │
          ▼
Text Chunking
(Recursive Splitter)
          │
          ▼
Generate Embeddings
(Nomic Embed Text)
          │
          ▼
Store Vectors
(ChromaDB)
```

# Question Answering Flow

```text
User Enters Question
          │
          ▼
Django Question View
          │
          ▼
Similarity Search
(ChromaDB Retriever)
          │
          ▼
Retrieve Relevant Chunks
          │
          ▼
Build Prompt
(Context + Question)
          │
          ▼
Gemma 3 via Ollama
          │
          ▼
Generate Answer
          │
          ▼
Display Answer to User
          │
          ▼
Save Chat History
(SQLite Database)
```
