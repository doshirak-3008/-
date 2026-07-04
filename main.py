import datetime
from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/")
@app.route("/index/")
def index():
    return render_template('index.html')

@app.route("/blog/")
def blog():
    current_year = datetime.datetime.now().strftime("%Y")
    return render_template("blog.html")

@app.route("/contacts/")
def contacts():
    return render_template("contacts.html")

@app.route("/art/")
def art():
    return render_template("art.html")


if __name__ == "__main__":
    app.run()