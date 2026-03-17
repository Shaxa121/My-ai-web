from flask import Flask, request, jsonify
import groq
import os

app = Flask(__name__)

# AI kaliti
GROQ_KEY = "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"
client = groq.Client(api_key=GROQ_KEY)

# Saytning ko'rinishi (HTML) shu yerning o'zida
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Master AI | Shaxzod</title>
    <style>
        body { background: #1a1a1a; color: white; font-family: sans-serif; text-align: center; padding: 50px; }
        #chat { max-width: 500px; margin: auto; background: #2a2a2a; padding: 20px; border-radius: 10px; }
        input { width: 80%; padding: 10px; border-radius: 5px; border: none; }
        button { padding: 10px; background: #007bff; color: white; border: none; cursor: pointer; }
    </style>
</head>
<body>
    <h1>🚀 Master AI Infinity</h1>
    <div id="chat">
        <div id="box" style="height: 300px; overflow-y: auto; text-align: left; margin-bottom: 20px;"></div>
        <input type="text" id="msg" placeholder="Savol yozing...">
        <button onclick="ask()">Send</button>
    </div>

    <script>
        async function ask() {
            let i = document.getElementById('msg');
            let b = document.getElementById('box');
            if(!i.value) return;
            
            b.innerHTML += '<p><b>Siz:</b> ' + i.value + '</p>';
            let res = await fetch('/chat', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({message: i.value})
            });
            let data = await res.json();
            b.innerHTML += '<p style="color: #00d4ff;"><b>AI:</b> ' + data.reply + '</p>';
            i.value = '';
            b.scrollTop = b.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return HTML_PAGE

@app.route('/chat', methods=['POST'])
def chat():
    user_text = request.json.get('message')
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": user_text}]
    )
    return jsonify({"reply": completion.choices[0].message.content})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
