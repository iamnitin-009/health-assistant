# -*- coding: utf-8 -*-
from flask import Flask, render_template, request, jsonify
import responses

app = Flask(__name__)

@app.route('/')
def home():
    """Render the main single-page application."""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Chat endpoint.
    Accepts JSON body:
    {
        "message": "user input text",
        "lang": "en" | "hi",
        "state": { ... } or null
    }
    """
    try:
        data = request.get_json() or {}
        user_message = data.get('message', '').strip()
        lang = data.get('lang', 'en')
        state = data.get('state')

        if not user_message:
            return jsonify({
                'message': 'No message provided.',
                'state': state,
                'emergency': False
            }), 400

        # Process message using rule-based chatbot logic
        res = responses.handle_message(user_message, state, lang)
        return jsonify(res)

    except Exception as e:
        app.logger.error(f"Error in /api/chat: {e}")
        return jsonify({
            'message': 'An internal server error occurred. Please try again.',
            'state': None,
            'emergency': False
        }), 500

@app.route('/api/tips', methods=['GET'])
def tips():
    """
    Health tips endpoint.
    Accepts query param: ?lang=en or ?lang=hi
    """
    try:
        lang = request.args.get('lang', 'en')
        tip = responses.get_random_tip(lang)
        return jsonify({'tip': tip})
    except Exception as e:
        app.logger.error(f"Error in /api/tips: {e}")
        return jsonify({'tip': 'Stay healthy and consult a doctor when unwell.'}), 500

if __name__ == '__main__':
    # Running on localhost port 5000 in debug mode for development
    app.run(host='127.0.0.1', port=5000, debug=True)
