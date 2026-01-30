# SOP: LLM Test Case Generation

## Goal
Generate comprehensive test scenarios in **Gherkin syntax (Cucumber)** for a given user input using a local LLM via Ollama.

## Inputs
1.  **Input Text**: String. The code, API specification, or requirement description.
2.  **Model**: String. The Ollama model tag (default: "llama3.2:3b").

## Logic (The "Recipe")
1.  **Validation**:
    *   Ensure `input_text` is not empty.
2.  **Prompt Construction**:
    *   System Role: "You are an expert QA engineer specializing in BDD (Behavior Driven Development)."
    *   Instructions: "Generate test scenarios in strict Gherkin syntax (Feature, Scenario, Given, When, Then). Do not include any code implementation, only the feature file content."
    *   User Content: Input Text.
3.  **Execution**:
    *   Call `ollama.chat` with the constructed messages.
4.  **Output Processing**:
    *   Extract `message.content` from the response.
    *   (Optional) Strip markdown code fences if the caller expects raw code, but for this app, we return the raw string and let the frontend handle display.

## Edge Cases
- **Ollama Down**: Return specific error message indicating connection failure.
- **Model Missing**: Return error suggesting `ollama pull <model>`.
- **Empty Output**: Return error indicating generation failure.
