from flask import Flask, render_template, request, jsonify
from subnet_engine import subnet_analysis

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        ip = request.form["ip"]
        cidr = request.form["cidr"]
        data = subnet_analysis(ip, int(cidr))
    return render_template("index.html", data=data)

@app.route("/api", methods=["GET"])
def api():
    ip = request.args.get("ip")
    cidr = request.args.get("cidr")
    return jsonify(subnet_analysis(ip, int(cidr)))

if __name__ == "__main__":
    app.run(debug=True)
