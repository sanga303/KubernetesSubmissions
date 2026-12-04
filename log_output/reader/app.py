import os

from flask import Flask, Response

LOG_FILE = os.environ.get("LOG_FILE", "/usr/src/app/files/log.txt")
PORT = int(os.environ.get("PORT", 3000))

app = Flask(__name__)


@app.route("/")
def show_log():
    try:
        with open(LOG_FILE) as f:          # open the file for reading
            content = f.read()             # read everything in it
    except FileNotFoundError:
        content = "No log entries yet.\n"  # the writer hasn't written anything yet
    return Response(content, mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
