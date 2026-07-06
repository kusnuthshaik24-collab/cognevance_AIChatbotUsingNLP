from flask import Flask, request, jsonify
from google import genai
from google.genai import types
import os

app = Flask(__name__)

# Initialize the modern GenAI Client
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "Online", "message": "Brain is running!"}), 200

@app.route('/chat', methods=['POST'])
def chat():
    user_data = request.get_json()
    if not user_data or 'message' not in user_data:
        return jsonify({"error": "Missing 'message' field"}), 400
        
    user_message = user_data['message']
    chat_history = user_data.get('history', [])
    
    try:
        # Reconstruct structural context turns for Google Gen AI
        formatted_contents = []
        for msg in chat_history:
            role = "user" if msg["role"] == "user" else "model"
            formatted_contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=msg["content"])]
                )
            )
            
        # Append current user prompt
        formatted_contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_message)]
            )
        )
        
        # Call the conversational LLM engine with the complete chat trajectory
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=formatted_contents,
        )
        bot_reply = response.text or "No reply received."
        
    except Exception as e:
        bot_reply = f"System Error calling AI Brain: {str(e)}"
        
    return jsonify({
        "response": bot_reply,
        "intent": "generative_ai",
        "confidence": 1.0
    })

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)