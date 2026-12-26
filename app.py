from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to my Dockerized Python Application!"

@app.route("/health")
def health():
    return {"status": "healthy"}

@app.route("/about")
def about():
    return "This application is deployed using Docker."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
