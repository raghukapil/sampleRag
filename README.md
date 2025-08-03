# AI Chatbot with React Frontend

This project consists of a Python Flask backend using LangChain with Ollama and a React frontend.

## Setup Instructions

### Backend Setup
1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Make sure Ollama is running with the llama3.2:1b model

3. Start the Flask server:
   ```bash
   python app.py
   ```
   The API will run on http://localhost:5000

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd chatbot-frontend
   ```

2. Install Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```
   The app will open at http://localhost:3000

## Usage
- Open your browser to http://localhost:3000
- Type your questions in the input field
- Press Enter or click Send to chat with the AI

## Files
- `main.py` - Original command-line chatbot
- `app.py` - Flask API server
- `chatbot-frontend/` - React frontend application