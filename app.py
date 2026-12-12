from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    word_count = 0
    char_count = 0

    if request.method == "POST":
        text = request.form.get("user_text", "")
        char_count = len(text)
        word_count = len(text.split())

    return render_template(
        "index.html",
        text=text,
        word_count=word_count,
        char_count=char_count
    )

if __name__ == "__main__":
    app.run(debug=True)