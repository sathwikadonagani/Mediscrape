from flask import Flask, request, jsonify, render_template
import pandas as pd
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load disease data from CSV
df = pd.read_csv("disease_symptoms_with_medicines.csv")  

# Ensure 'Cure' column exists and replace NaN values
df.fillna("", inplace=True)

# Convert DataFrame to dictionary records
disease_data = df.to_dict(orient="records")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["GET"])
def search_disease():
    symptom = request.args.get("symptom", "").lower().strip()
    print(f"Searching for: {symptom}")  # Debugging

    # Search for diseases that contain the symptom
    results = [d for d in disease_data if symptom in d.get("Symptoms", "").lower()]
    
    # Remove invalid keys (like "Unnamed: 3" if present)
    for r in results:
        r.pop("Unnamed: 3", None)

    print(f"Matches found: {results}")  # Debugging
    return jsonify(results)

# Handle missing favicon to prevent 404 errors
@app.route('/favicon.ico')
def favicon():
    return '', 204  # No content response

if __name__ == "__main__":
    app.run(debug=True)








