import ollama
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_test_cases(input_text: str, model: str = "llama3.2:3b") -> str:
    """
    Generates test cases using Ollama based on the architecture/generation_sop.md.
    
    Args:
        input_text (str): The code or requirement to test.
        model (str): The Ollama model to use.

    Returns:
        str: The generated response content.

    Raises:
        Exception: If Ollama is unreachable or fails.
    """
    if not input_text:
        raise ValueError("Input text cannot be empty.")

    # SOP Step 2: Prompt Construction
    system_prompt = (
        "You are an expert QA engineer specializing in BDD (Behavior Driven Development). "
        "Task: Generate comprehensive test scenarios in strict Gherkin syntax (Feature, Scenario, Given, When, Then). "
        "Format: Return only the code block containing the Feature content. Do not include implementation code or explanations."
    )
    
    messages = [
        {
            'role': 'system',
            'content': system_prompt
        },
        {
            'role': 'user',
            'content': input_text
        }
    ]

    try:
        logger.info(f"Sending request to Ollama with model: {model}")
        
        # SOP Step 3: Execution
        response = ollama.chat(model=model, messages=messages)
        
        # SOP Step 4: Output Processing
        generated_content = response['message']['content']
        
        return generated_content
        
    except Exception as e:
        logger.error(f"Ollama generation failed: {e}")
        raise e
