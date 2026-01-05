from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    data = None

    if request.method == "POST":
        data = {
            "nama": request.form.get("nama"),
            "umur": request.form.get("umur")
        }

    return render_template("index.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
