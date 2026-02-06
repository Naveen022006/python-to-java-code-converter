from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Warning: GEMINI_API_KEY not found in environment variables.")

genai.configure(api_key=api_key)

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route("/convert", methods=["POST"])
def convert_code():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    try:
        python_code = file.read().decode("utf-8")
    except UnicodeDecodeError:
        return jsonify({"error": "File must be a valid text file"}), 400

    prompt = f"""
Convert the following Python code into equivalent Java code.
RETURN ONLY THE JAVA CODE and nothing else.
Do not include markdown backticks (```java) or conversational text.
Follow Java best practices.
DO NOT ADD COMMENTS.

Python Code:
{python_code}
"""

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        
        # Clean up response if model ignores "ONLY CODE" instruction
        java_code = response.text
        if java_code.startswith("```java"):
            java_code = java_code.replace("```java", "", 1)
        if java_code.startswith("```"):
            java_code = java_code.replace("```", "", 1)
        if java_code.endswith("```"):
            java_code = java_code.rsplit("```", 1)[0]
            
        return jsonify({
            "java_code": java_code.strip()
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
