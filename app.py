from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)

# Replace with your exact GitHub Pages URL (no trailing slash)
# Use "*" only during local testing, then lock it down to your domain
ALLOWED_ORIGINS = [
    "https://yourusername.github.io",
    "http://127.0.0.1:5500"
]

CORS(app, resources={r"/api/*": {"origins": ALLOWED_ORIGINS}})

@app.route("/api/recommend", methods=["POST"])
def recommend():
    data = request.get_json() or {}
    user_need = data.get("need", "").lower()

    # Example dynamic logic (could be a calculator, AI helper, or filter)
    if "solar" in user_need or "power" in user_need:
        product_id = "solar-kit-01"
        advice = "For off-grid laptops and studio lights, go with a pure sine wave inverter setup."
    else:
        product_id = "mic-kit-02"
        advice = "For clear mobile recording outdoors, a dual wireless lapel mic gives the best value."

    # Return only IDs/data; keep the actual affiliate URLs safely on the static front end
    return jsonify({
        "status": "ok",
        "recommended_id": product_id,
        "advice": advice
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
