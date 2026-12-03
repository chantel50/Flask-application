import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify(
        message="Hello from Docker!",
        env=os.getenv("APP_ENV", "dev"),
    )


@app.route("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    # 0.0.0.0 = listen on all interfaces, required inside a container
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))