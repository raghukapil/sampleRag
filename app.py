from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import ChatBot

app = Flask(__name__)
CORS(app)

chatbot = ChatBot()

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'Question is required'}), 400
        
        result = chatbot.get_response(question)
        return jsonify({'response': result})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)