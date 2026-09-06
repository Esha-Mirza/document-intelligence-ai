import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, jsonify, render_template

from utils.document_parser import process_uploaded_file
from agents import summary_agent, redflag_agent, decision_agent

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze_document():
    try:
        if "file" not in request.files or request.files["file"].filename == "":
            return jsonify({"error": "No file uploaded"}), 400

        uploaded = request.files["file"]
        file_bytes = uploaded.read()
        content_type = uploaded.mimetype

        text = process_uploaded_file(file_bytes, content_type)

        if text.startswith("Error") or text.startswith("Unsupported"):
            return jsonify({"error": text})

        # The three agents are independent LLM calls with no shared state, so
        # running them concurrently means the total wait is roughly the
        # slowest single agent instead of the sum of all three.
        with ThreadPoolExecutor(max_workers=3) as pool:
            summary_future = pool.submit(summary_agent.run, text)
            redflag_future = pool.submit(redflag_agent.run, text)
            decision_future = pool.submit(decision_agent.run, text)

            summary = summary_future.result()
            redflags = redflag_future.result()
            decisions = decision_future.result()

        return jsonify({
            "filename": uploaded.filename,
            "summary": summary,
            "redflags": redflags,
            "decisions": decisions,
        })
    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(debug=True, port=8000)
