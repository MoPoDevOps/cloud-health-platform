import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(
        status="ok",
        message=os.getenv("LAB_MESSAGE", "Hello from Mo"),
        version="1.0",
    )
