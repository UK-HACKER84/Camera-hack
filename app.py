from flask import Flask, render_template

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Health Check (Deploy کیلئے)
@app.route("/health")
def health():
    return {
        "status": "online",
        "message": "UK HACKER Server Running"
    }


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )