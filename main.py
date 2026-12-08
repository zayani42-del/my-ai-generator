# my-ai-generator/main.py
from flask import Flask, request, jsonify
from transformers import pipeline

app = Flask(__name__)
generator = pipeline("text-generation", model="gpt2")

@app.route("/generate", methods=["POST"])
def generate_text():
    prompt = request.json.get("prompt", "Bonjour !")
    response = generator(prompt, max_length=50, num_return_sequences=1)
    return jsonify({"generated_text": response[0]["generated_text"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
