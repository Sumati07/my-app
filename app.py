from flask import Flask
app = Flask(__name__)
@app.route("/")
def hello():
   return "Hello from AWS DevOps Project!"
if __name__ == "__main__":
    debug =True #allows the server to reload automatically when you save changes
app.run (host="0.0.0.0", port=5000, debug=True)