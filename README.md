# RAG Application – Docker-Based Deployment

A containerised Retrieval-Augmented Generation (RAG) application built using **FastAPI, Ollama, ChromaDB, and Docker Compose**.

The project provides a modular environment for document ingestion, vector storage, semantic retrieval, and LLM-powered question answering.

## 1. Project Overview

The objective of this project is to develop a locally hosted RAG application using Docker containers.

Instead of installing and managing every dependency directly on the host machine, Docker provides isolated environments for the application, development tools, vector database, and LLM runtime.

### Key Capabilities

- REST API development using FastAPI.
- Local LLM inference using Ollama.
- Text embeddings using Nomic Embed Text.
- Vector storage using ChromaDB.
- Containerised development using Docker Compose.
- Interactive development using JupyterLab.
- Persistent storage for models and vector database data.

## 2. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Backend | FastAPI | REST API development |
| Programming Language | Python 3.11 | Application development |
| LLM Runtime | Ollama | Local LLM execution |
| Generation Model | Qwen 2.5 7B | Text generation |
| Embedding Model | Nomic Embed Text | Document embeddings |
| Vector Database | ChromaDB | Vector storage and retrieval |
| Development Environment | JupyterLab | Interactive development |
| Containerisation | Docker | Application isolation |
| Orchestration | Docker Compose | Multi-container management |

## 3. Project Architecture

The application uses four Docker services:

1. **App:** Runs the FastAPI backend.
2. **Jupyter:** Provides an interactive development environment.
3. **Ollama:** Hosts the local language and embedding models.
4. **ChromaDB:** Stores and retrieves document embeddings.

### Service Communication

Docker Compose creates an internal network through which services communicate using their service names.

| Service | Internal Address | Host Address |
|---|---|---|
| FastAPI | `app:8000` | `http://localhost:8000` |
| JupyterLab | `jupyter:8888` | `http://localhost:8888/lab` |
| Ollama | `ollama:11434` | `http://localhost:11434` |
| ChromaDB | `chroma:8000` | `http://localhost:8001` |

## 4. Project Structure

```text
RAG_Docker/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── notebooks/
│
├── scripts/
│
├── data/
│   └── documents/
│
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 5. Prerequisites

Install the following software:

- Docker Desktop
- Git
- GitHub account

The application uses Docker containers, so Python dependencies and AI models do not need to be installed directly on the host machine.

## 6. Getting Started

### Step 1: Clone the Repository

```bash
git clone https://github.com/Anish00007/RAG_Docker.git

cd RAG_Docker
```

### Step 2: Configure Environment Variables

Create your local environment file:

```bash
cp .env.example .env
```

The `.env` file contains local configuration and is excluded from GitHub.

### Step 3: Build and Start Containers

```bash
docker compose up -d --build
```

This builds the application images and starts the configured services.

### Step 4: Download Ollama Models

Download the required models:

```bash
docker exec -it rag-ollama ollama pull qwen2.5:7b

docker exec -it rag-ollama ollama pull nomic-embed-text
```

Verify downloaded models:

```bash
docker exec -it rag-ollama ollama list
```

### Step 5: Verify Running Containers

```bash
docker compose ps
```

## 7. Access the Services

After starting the containers, access the services using the following URLs:

| Service | URL |
|---|---|
| FastAPI Application | http://localhost:8000 |
| FastAPI Swagger Documentation | http://localhost:8000/docs |
| JupyterLab | http://localhost:8888/lab |
| Ollama API | http://localhost:11434 |
| ChromaDB | http://localhost:8001 |

## 8. Useful Docker Commands

| Command | Purpose |
|---|---|
| `docker compose up -d` | Start containers |
| `docker compose up -d --build` | Rebuild and start containers |
| `docker compose down` | Stop and remove containers |
| `docker compose ps` | View container status |
| `docker compose logs -f` | View service logs |
| `docker compose restart` | Restart services |
| `docker images` | List Docker images |
| `docker volume ls` | List Docker volumes |

## 9. Data and Model Persistence

The project uses persistent storage to avoid downloading models or recreating database files every time containers restart.

- **Ollama models:** Stored in a Docker named volume.
- **ChromaDB:** Stored in the local `chroma_db/` directory.
- **Documents:** Stored locally under `data/documents/`.
- **Application source code:** Mounted into the containers for development.

Large model files, generated vector databases, environment secrets, and document contents are not included in the GitHub repository.

## 10. Security and Repository Guidelines

The following files and directories are intentionally excluded from version control:

- `.env` – local environment configuration.
- `chroma_db/` – generated vector database.
- `data/documents/` – local document files.
- `.venv/` – local Python environment.
- `__pycache__/` – generated Python cache files.

Publicly downloadable dependencies and models are retrieved during setup instead of being committed to the repository.

## 11. Project Development Roadmap

- [x] Docker-based project environment.
- [x] FastAPI application foundation.
- [x] Ollama container integration.
- [x] ChromaDB container integration.
- [x] JupyterLab development environment.
- [ ] Document loading and ingestion.
- [ ] Text splitting and preprocessing.
- [ ] Embedding generation.
- [ ] Vector database integration.
- [ ] Semantic retrieval.
- [ ] LLM-powered question answering.
- [ ] RAG evaluation and optimisation.
- [ ] Production deployment.

---

**Author:** Anish Kumar Gupta

**Project:** Docker-Based Retrieval-Augmented Generation Application