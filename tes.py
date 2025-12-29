from flask import Flask
from flask import request
from markupsafe import escape
from flask import render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        nama = request.form.get("nama")
        umur = request.form.get("umur")
        jurusan = request.form.get("jurusan")
    else:
        nama = "Muhammad Fawwaz Naufal Dzulfikar"
        umur = 10
        jurusan = "Mahasiswa TI"

    return render_template(
        "index.html",
        nama=nama,
        umur=umur,
        jurusan=jurusan
    )

@app.route("/hello")
def hello():
    name = request.args.get("name", "flask")
    return f"Hello {escape(name)}"

if __name__ == "__main__":
    app.run(debug=True)
