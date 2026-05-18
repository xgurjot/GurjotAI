from flask import Flask, render_template, request
import wikipedia

app = Flask(__name__)

chat_history = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        question = request.form["question"]

        lower = question.lower()

        if "hi" in lower:

            answer = "Hello 👋 I am GurjotAI!"

        elif "who is gurjot singh" in lower:

            answer = """
Gurjot Singh is a young innovator, author and future scientist from India.

He is passionate about:
- AI
- Space science
- Climate science
- Wormholes
- Time travel concepts

He is the owner and creator of GurjotAI 🌌🚀
"""

        else:

            try:

                answer = wikipedia.summary(question, sentences=5)

            except:

                answer = "Sorry 😔 I couldn't find information."

        chat_history.append({
            "question": question,
            "answer": answer
        })

    return render_template(
        "index.html",
        history=chat_history
    )

if __name__ == "__main__":
    app.run(debug=True)