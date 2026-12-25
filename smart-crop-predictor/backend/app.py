from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
import pickle

app = Flask(__name__)
CORS(app)

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    db = client["crop_db"]
    collection = db["predictions"]
    print("MongoDB Connected")
except:
    collection = None
    print("MongoDB not connected, running without DB")

model, le_crop, le_region, le_season = pickle.load(open("crop_model.pkl", "rb"))

@app.route('/')
def home():
    return jsonify({"message": "Smart Crop Price Predictor API Running"})

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = [[
        le_crop.transform([data['crop']])[0],
        le_region.transform([data['region']])[0],
        le_season.transform([data['season']])[0],
        int(data['month']), float(data['rainfall']), float(data['temperature'])
    ]]
    price = float(model.predict(features)[0])
    result = {**data, "predicted_price": round(price, 2)}
    if collection is not None:
        collection.insert_one(result.copy())
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)