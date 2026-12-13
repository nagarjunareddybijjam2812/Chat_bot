from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai

load_dotenv()
app = Flask(__name__, template_folder=".")
client = genai.Client()
chat = client.chats.create(model="gemini-2.5-flash")


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/chat")
def reply():
    message = request.json.get("message", "")
    response = chat.send_message(message)
    return jsonify({"reply": response.text})


if __name__ == "__main__":
    app.run(debug=True) #hii
 