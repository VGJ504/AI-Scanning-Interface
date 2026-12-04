from flask import Flask, render_template, jsonify
import subprocess

app = Flask(__name__)

LAB_TARGET = "scanme.nmap.org"  # replace with lab host

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan")
def scan():
    cmd = [
        "nmap",
        "-F",          # fast scan
        "-sT",         # TCP connect scan
        LAB_TARGET
    ]

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    return jsonify({"target": LAB_TARGET,
                    "output": result.stdout})

if __name__ == "__main__":
    app.run(debug=True)
