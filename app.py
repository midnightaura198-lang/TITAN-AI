from flask import Flask, render_template_string, request, jsonify
import os
import json
import urllib.request
import urllib.error

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>TITAN AI</title>

<meta name="viewport" content="width=device-width, initial-scale=1">

<meta name="google-site-verification" content="5SaAqsitpXmW_yAdt3Rb0z-K">

<style>
body {
    background: #080808;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 20px;
}

h1 {
    color: #00eaff;
}

#chat {
    max-width: 500px;
    margin: auto;
    height: 350px;
    overflow-y: auto;
    border: 1px solid #00eaff;
    padding: 10px;
    text-align: left;
    overflow-wrap: anywhere;
}

input {
    padding: 13px;
    width: 65%;
    background: #151515;
    color: white;
    border: 1px solid #00eaff;
}

button {
    padding: 13px;
    background: #00eaff;
    border: none;
    cursor: pointer;
}
</style>
</head>

<body>

<h1>⚡ TITAN AI</h1>
<p>Welcome to Titan AI</p>

<div id="chat"></div>

<br>

<input id="msg" placeholder="Ask Titan anything...">
<button onclick="send()">Send</button>

<script>

async function send() {

    let input = document.getElementById("msg");
    let msg = input.value.trim();

    if (!msg) return;

    let chat = document.getElementById("chat");

    function addMessage(name, text) {
        let p = document.createElement("p");
        let b = document.createElement("b");

        b.textContent = name + ": ";
        p.appendChild(b);
        p.appendChild(document.createTextNode(text));

        chat.appendChild(p);
    }

    addMessage("You", msg);

    input.value = "";

    try {

        let response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: msg
            })
        });

        let data = await response.json();

        addMessage("TITAN", data.reply || "No response.");

    } catch (error) {

        addMessage("TITAN", "Connection error.");

    }

    chat.scrollTop = chat.scrollHeight;
}

document.getElementById("msg").addEventListener(
    "keydown",
    function(e) {
        if (e.key === "Enter") send();
    }
);

</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({
            "reply": "Please enter a message."
        }), 400

    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        return jsonify({
            "reply": "Gemini API key is not configured."
        }), 503

    url = (
        "https://generativelanguage.googleapis.com/"
        "v1beta/models/gemini-3.5-flash-lite:generateContent"
    )

    payload = {
        "contents": [{
            "parts": [{
                "text": message
            }]
        }]
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        },
        method="POST"
    )

    try:

        with urllib.request.urlopen(req, timeout=45) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        reply = result["candidates"][0]["content"]["parts"][0]["text"]

        return jsonify({
            "reply": reply
        })

    except urllib.error.HTTPError as error:

        print(
            "Gemini API Error:",
            error.read().decode("utf-8")
        )

        return jsonify({
            "reply": "Gemini API error. Please check API configuration."
        }), 502

    except Exception as error:

        print("Error:", error)

        return jsonify({
            "reply": "Something went wrong."
        }), 500


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
