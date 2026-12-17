from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>TITAN AI</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
    background: #080808;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 20px;
}
h1 { color: #00eaff; }
#chat {
    max-width: 500px;
    margin: auto;
    height: 350px;
    overflow-y: auto;
    border: 1px solid #00eaff;
    padding: 10px;
    text-align: left;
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
    chat.innerHTML += "<p><b>You:</b> " + msg + "</p>";
    input.value = "";

    let response = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    });

    let data = await response.json();
    chat.innerHTML += "<p><b>TITAN:</b> " + data.reply + "</p>";
    chat.scrollTop = chat.scrollHeight;
}

document.getElementById("msg").addEventListener("keydown", function(e) {
    if(e.key === "Enter") send();
});
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").lower
