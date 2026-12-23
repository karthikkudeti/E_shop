from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "welcome to shop"
@app.route("/login")
def login():
    return "login comming soon"
@app.route("/products")
def products():
    return "products comming soon"
@app.route("/cart")
def cart():
    return "cart comming soon"

if __name__ =="__main__":
    app.run()

