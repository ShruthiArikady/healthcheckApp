from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyse", methods=["POST"])
def analyse():
    data = request.json
    
    print("Received data:", data)  # add this to see what's coming in
    
    if not data:
        return jsonify({"error": "No data received"}), 400
    
    symptoms = data.get("symptoms", "")
    
    print("Symptoms:", symptoms)  # and this
    
    if not symptoms or len(symptoms.strip()) < 3:
        return jsonify({"error": "Please describe your symptoms"}), 400

    from services.symptom_service import analyse_symptoms
    result = analyse_symptoms(symptoms)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5003)