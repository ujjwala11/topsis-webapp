import os
import sys

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from flask import Flask, render_template, request, send_file
from topsis_ujjwala_102317185.topsis import calculate_topsis

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
RESULT_FOLDER = os.path.join(BASE_DIR, "results")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        file = request.files["file"]
        weights = request.form["weights"]
        impacts = request.form["impacts"]

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        result_path = os.path.join(RESULT_FOLDER, "result.csv")

        try:
            calculate_topsis(filepath, weights, impacts, result_path)

            return send_file(
                result_path,
                as_attachment=True,
                download_name="topsis_result.csv"
            )

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template("index.html")


import os
import sys

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from flask import Flask, render_template, request, send_file
from topsis_ujjwala_102317185.topsis import calculate_topsis

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
RESULT_FOLDER = os.path.join(BASE_DIR, "results")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        file = request.files["file"]
        weights = request.form["weights"]
        impacts = request.form["impacts"]

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        result_path = os.path.join(RESULT_FOLDER, "result.csv")

        try:
            calculate_topsis(filepath, weights, impacts, result_path)

            return send_file(
                result_path,
                as_attachment=True,
                download_name="topsis_result.csv"
            )

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template("index.html")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)


