import os

from flask import Flask

PORT = int(os.environ.get("PORT", 3000))
counter = 0                      # lives in memory, starts at 0 on every restart

app = Flask(__name__)


@app.route("/pingpong")
def pingpong():
    global counter               # we want to change the variable outside this function
    response = f"pong {counter}\n"
    counter += 1                 # the next request gets the next number
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
