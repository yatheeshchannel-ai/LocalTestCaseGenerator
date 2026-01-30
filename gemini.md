# Project Constitution (gemini.md)

## Discovery Answers
- **North Star:** Local LLM Testcase generator based on User input with a stored Template, using Ollama (llama3.2).
- **Integrations:** Ollama (local).
- **Source of Truth:** NA (Input provided via UI).
- **Delivery Payload:** Web UI Chat Interface.
- **Behavioral Rules:** Input -> Local LLM (Ollama) -> Output.

## Data Schemas

### 1. API Payload (Frontend <-> Backend)
**Request (POST /generate):**
```json
{
  "input_text": "string",  // The code or requirement to test
  "model": "llama3.2:3b"      // Default model
}
```

**Response:**
```json
{
  "success": true,
  "test_cases": "markdown string", // The generated test code
  "error": null
}
```

### 2. Internal Prompt Template
The system will use a strict template structure:
```text
System: You are an expert QA engineer.
User Input: {input_text}
Task: Generate comprehensive test cases for the above input.
Format: Return only the code block.
```

## Behavioral Rules
- **Tone:** Professional, precise.
- **Constraint:** Output MUST be valid code (e.g., Python unittest/pytest) wrapped in markdown.
- **Model:** Default to `llama3.2`.
- **UI:** Aesthetic, dark mode, glassmorphism.

## Architectural Invariants
- **Backend:** Python (Flask/FastAPI) to handle Ollama communication.
- **Frontend:** Vanilla HTML/CSS/JS (Single Page Application).
- **Local:** No external API calls outside of localhost:11434 (Ollama).
