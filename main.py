from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Tu clave de API de DeepSeek (la pegarás más abajo en los "Secretos")
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY")
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

@app.route('/run-prompt', methods=['POST'])
def run_prompt():
    data = request.get_json()
    prompt = data.get('prompt', '')
    system_prompt = data.get('system_prompt', 'Eres un analista de mercado experto. Devuelve respuestas claras y estructuradas.')
    
    if not prompt:
        return jsonify({"error": "Falta el prompt"}), 400
    
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt}
    ]
    
    payload = {
        "model": "deepseek-chat",
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 4000
    }
    
    try:
        response = requests.post(DEEPSEEK_URL, json=payload, headers=headers, timeout=120)
        response.raise_for_status()
        result = response.json()
        # Extraemos solo el texto de la respuesta
        reply = result['choices'][0]['message']['content']
        return jsonify({"output": reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)