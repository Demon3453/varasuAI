from flask import Flask, render_template, request, jsonify, session
from agent import VarasuAgent
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)

agent = VarasuAgent()

@app.route('/')
def index():
    session.clear()
    return render_template('index.html')

@app.route('/result')
def result():
    return render_template('result.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    result = agent.analyze_inheritance(data)
    return jsonify(result)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    context = data.get('context', {})
    response = agent.chat(user_message, context)
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)