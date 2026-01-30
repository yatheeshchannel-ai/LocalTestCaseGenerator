# Ollama Test Case Generator

A local, AI-powered tool to generate Gherkin test scenarios from user requirements using Ollama (Llama 3.2).

## Prerequisites

Before running this application on a new machine, ensure you have the following installed:

1.  **Ollama**: [Download and Install Ollama](https://ollama.com/)
2.  **Python 3.10+**: [Download Python](https://www.python.org/downloads/)
3.  **Git** (Optional): To clone the repository.

## Setup Instructions

### 1. Model Setup
Ensure Ollama is running and pull the required model:
```bash
ollama serve
# In a new terminal:
ollama pull llama3.2:3b
```

### 2. Project Setup
Copy this project folder to the new machine. Then, open a terminal in the project folder:

```bash
# Create a virtual environment (Recommended)
python -m venv venv
# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

# Install Dependencies
pip install -r requirements.txt
```

### 3. Running the Application
Start the Flask server. This acts as both the backend and web server.

```bash
python backend/app.py
```

### 4. Access the UI
Open your web browser and navigate to:
**http://localhost:5000**

## Project Structure
- `backend/app.py`: The Flask server connecting to Ollama.
- `tools/`: Deterministic scripts for LLM interaction (The logic layer).
- `architecture/`: SOPs defining the business logic.
- `index.html`, `style.css`, `script.js`: The Frontend UI.

## Troubleshooting
- **404 Model Not Found**: Run `ollama list` to see installed models. Update `script.js` if you want to use a different model tag.
- **Connection Refused**: Ensure the Flask app is running (`python backend/app.py`) and Ollama is running (`ollama serve`).
