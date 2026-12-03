from flask import Flask, render_template, request
from port_checker import validate_port, check_port

app = Flask(__name__)

# The website only checks this computer, for safety
HOST = "127.0.0.1"

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    if request.method == "POST":
        try:
            port = validate_port(request.form.get("port", "").strip())
            status = check_port(HOST, port)
            result = {"port": port, "status": status}
        except ValueError as e:
            error = str(e)
    return render_template("index.html", result=result, error=error)

if __name__ == "__main__":
    app.run(debug=True)