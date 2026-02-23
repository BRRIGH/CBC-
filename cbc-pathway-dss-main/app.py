from flask import Flask, request, jsonify
from logic import get_recommendation

app = Flask(__name__)

# Basic test route to check if the server is running
@app.route('/', methods=['GET'])
def home():
    return "CBC Decision Support System Backend is Live!"

# The main endpoint the Frontend guy will use
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get data sent from the Frontend
        data = request.get_json()
        
        # Extract individual grades
        math = data.get('math', 0)
        science = data.get('science', 0)
        humanities = data.get('humanities', 0)
        
        # Get the recommendation from our logic engine
        result = get_recommendation(math, science, humanities)
        
        return jsonify({
            "status": "success",
            "result": result
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

if __name__ == "__main__":
    app.run(debug=True)