import os
import requests
from flask import Flask, render_template, jsonify
from dotenv import load_dotenv

# .envファイルが存在する場合のみ読み込む（ローカル環境用）
load_dotenv()

app = Flask(__name__)

# 環境変数からAPIキーを取得
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
# モデル名はユーザーの要望に合わせて設定
MODEL_NAME = "gemini-2.5-flash"

@app.route('/')
def index():
    # templatesフォルダ内のindex.htmlを返す
    return render_template('index.html')

@app.route('/api/trivia', methods=['POST'])
def get_trivia():
    if not GEMINI_API_KEY:
        return jsonify({"error": "API Key is missing"}), 500

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
    
    payload = {
        "contents": [{
            "parts": [{
                "text": "あなたは雑学仙人です。面白くてわかりやすい、みんなが知らない珍しい雑学を1つ、120文字程度の平文で教えてください。"
            }]
        }]
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        
        # Geminiのレスポンスからテキストを抽出
        fact = data['candidates'][0]['content']['parts'][0]['text']
        return jsonify({"fact": fact})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": "Failed to fetch trivia"}), 500

if __name__ == '__main__':
    # ローカル実行用
    app.run(debug=True)