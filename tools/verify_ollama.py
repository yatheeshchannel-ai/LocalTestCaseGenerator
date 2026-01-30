import requests
import sys

def verify_ollama():
    try:
        # Check if Ollama is running
        print("Checking Ollama connection...")
        response = requests.get('http://localhost:11434/')
        if response.status_code == 200:
            print("SUCCESS: Ollama is reachable at http://localhost:11434")
        else:
            print(f"ERROR: Ollama responded with status code {response.status_code}")
            sys.exit(1)

        # Check for model availability
        print("Checking for 'llama3.2' model...")
        models_response = requests.get('http://localhost:11434/api/tags')
        if models_response.status_code == 200:
            models = models_response.json().get('models', [])
            model_names = [m['name'] for m in models]
            print(f"Available models: {model_names}")
            
            # Flexible matching for llama3.2 (ignoring tags like :latest if user just said llama3.2)
            found = any('llama3.2' in m for m in model_names)
            if found:
                print("SUCCESS: Model 'llama3.2' found.")
            else:
                print("WARNING: Model 'llama3.2' NOT found. Please run 'ollama pull llama3.2'")
        else:
            print("ERROR: Could not list models.")
            
    except requests.exceptions.ConnectionError:
        print("CRITICAL ERROR: Could not connect to Ollama. Is it running?")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    verify_ollama()
