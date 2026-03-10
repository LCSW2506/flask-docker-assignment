from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return os.getenv("APP_MESSAGE", "Message not set")

@app.route("/health")
def health():
    return os.getenv("APP_HEALTH", "Health not set")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)