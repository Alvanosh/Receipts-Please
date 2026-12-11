
import os
from flask import Flask, jsonify

app = Flask(__name__)

FLAG = os.environ.get(
    "CTF_FLAG",
    "OXCODE{RECEIPTS_PLEASE_INTERNAL_ARCHIVE}"
)

@app.get("/health")
def health():
    return jsonify(status="ok", service="archive-vault")

@app.get("/flag")
def flag():
    return jsonify(
        archive="northstar-receipt-vault",
        status="sealed",
        receipt=FLAG
    )

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=9000)
