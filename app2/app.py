from flask import Flask, jsonify
import os, random, socket

app = Flask(__name__)

@app.route("/")
def root():
    return "This is backend app2! Host: " + socket.gethostname() + "\n"

@app.route("/flip")
def flip():
    result = random.choice(["HEADS", "TAILS"])
    worker = os.getenv("WORKER_ID", "app2")
    return jsonify({"worker": worker, "result": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0")