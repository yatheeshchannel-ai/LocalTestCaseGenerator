import os
from flask import Flask, request, jsonify
from flask_cors import CORS
# Import the Layer 3 Tool
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.generate_llm_tests import generate_test_cases

app = Flask(__name__, static_folder='../', static_url_path='/')
CORS(app)  # Enable CORS for frontend

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/generate', methods=['POST'])
def generate_tests():
    data = request.get_json()
    
    if not data or 'input_text' not in data:
        return jsonify({"success": False, "error": "Missing input_text"}), 400
    
    input_text = data['input_text']
    model = data.get('model', 'llama3.2')
    
    try:
        # Layer 2 Navigation: Call the Layer 3 Tool
        generated_content = generate_test_cases(input_text, model=model)
        
        return jsonify({
            "success": True, 
            "test_cases": generated_content,
            "error": None
        })
        
    except ValueError as ve:
        return jsonify({"success": False, "error": str(ve)}), 400
    except Exception as e:
        print(f"Error calling Ollama Tool: {e}")
        return jsonify({
            "success": False, 
            "error": str(e)
        }), 500

if __name__ == '__main__':
    # Running on 0.0.0.0 to be accessible, though localhost is fine for this local tool
    app.run(host='0.0.0.0', port=5000, debug=True)
