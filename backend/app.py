from flask import Flask
from flask_cors import CORS
from routes import register_routes

app = Flask(__name__)

CORS(app)

register_routes(app)

@app.route("/")
def home():
    return "AI-Based UAV Health Monitoring System"

if __name__ == "__main__":
    app.run(debug=True)