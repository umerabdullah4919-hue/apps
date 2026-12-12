from flask import Flask, render_template, request
import math

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
  text = ""
  word_count = 0
  char_count = 0
  char_no_space = 0
  sentence_count = 0
  reading_time_sec = 0

  if request.method == "POST":
    text = request.form.get("user_text", "")
    char_count = len(text)
    words = text.split()
    word_count = len(words)
    char_no_space = len("".join(words))

    sentences = [
        s.strip()
        for s in text.replace("!", ".").replace("?", ".").split(".")
        if s.strip()
    ]
    sentence_count = len(sentences)

    if word_count > 0:
      reading_time_sec = max(1, math.ceil((word_count / 200) * 60))

  return render_template(
      "index.html",
      text=text,
      word_count=word_count,
      char_count=char_count,
      char_no_space=char_no_space,
      sentence_count=sentence_count,
      reading_time_sec=reading_time_sec,
  )


if __name__ == "__main__":
  app.run(debug=True)