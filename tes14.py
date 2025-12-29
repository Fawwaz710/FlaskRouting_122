from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/")
def index():
   return render_template("index1.html")

@app.route("/inputnama")
def index2():
   return render_template("index2.html")

@app.route("/tampilannama")
def index3():
   nama= request.args.get("nama_mhs", "Flask 2")
   return render_template("index3.html", nama1=nama)   
if __name__ == '__main__':
   app.run(debug = True)