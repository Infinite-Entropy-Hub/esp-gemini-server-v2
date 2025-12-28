import os
from flask import Flask, request, jsonify
import google.generativeai as genai
import socket
# --- CONFIGURATION ---
API_KEY = "AIzaSyDY3idap0h68lp4kiXfJYViG54IgMu7wD4" 

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-flash-latest')

# Initialize Chat with History
chat = model.start_chat(history=[])

app = Flask(__name__)

@app.route('/ask', methods=['POST'])
def ask_gemini():
    try:
        data = request.json
        user_question = data.get('text', '')
        
        print(f"\n[You]: {user_question}")
        
        if not user_question:
            return jsonify({"reply": "Error: Empty text"}), 400

        # Send message to the existing chat session (preserves context)
        response = chat.send_message(user_question)
        answer = response.text
        
        # Clean text for ESP display
        clean_answer = answer.replace('*', '').strip()
        
        print(f"[Gemini]: {clean_answer[:100]}...") 

        return jsonify({"reply": clean_answer})

    except Exception as e:
        print(f"Error: {e}")
        # Reset chat if it crashes
        return jsonify({"reply": "Error. Chat reset."}), 500

if __name__ == '__main__':
    # Cloud servers use the 'PORT' environment variable
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)