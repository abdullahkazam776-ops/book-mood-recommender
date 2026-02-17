import os
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

app = Flask(__name__)
CORS(app)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        data = request.json

        mood = data.get("mood")
        genre = data.get("genre")
        length = data.get("length")
        depth = data.get("depth")

        prompt = f"""
        Recommend ONE book based on:
        Mood: {mood}
        Genre: {genre}
        Length preference: {length}
        Reading depth: {depth}

        Format response like:

        📖 Book Name:
        ✍ Author:
        💡 Why it matches:
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Latest working model
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        result = response.choices[0].message.content

        return jsonify({"recommendation": result})

    except Exception as e:
        return jsonify({"error": str(e)})

@app.route("/test")
def test():
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say hello"}]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    app.run(debug=True)
