import requests
import os
from flask import Flask, request, jsonify

app = Flask(__name__)
API_KEY = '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'

def ask_ai(prompt):
    # Liste ordonnée des modèles gratuits à tester
    free_models = [
        'google/gemini-2.0-flash-exp:free',
        'meta-llama/llama-3.2-3b-instruct:free',
        'mistralai/pixtral-12b:free',
        'qwen/qwen-2-7b-instruct:free',
        'microsoft/phi-3-mini-128k-instruct:free'
    ]
    
    for model in free_models:
        try:
            print(f"Tentative avec: {model}")
            res = requests.post(
                url='https://openrouter.ai/api/v1/chat/completions',
                headers={'Authorization': f'Bearer {API_KEY}', 'Content-Type': 'application/json'},
                json={'model': model, 'messages': [{'role': 'user', 'content': prompt}], 'timeout': 10}
            )
            if res.status_code == 200:
                return res.json()['choices'][0]['message']['content']
            else:
                print(f"Échec {model}: Code {res.status_code}")
                continue
        except Exception as e:
            print(f"Erreur technique sur {model}: {e}")
            continue
            
    return "Désolé, tous nos serveurs gratuits sont occupés. Réessaie dans un instant !"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    msg = data.get('message', 'Salut')
    return jsonify({'reply': ask_ai(msg)})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
