#!/usr/bin/env python3

import argparse
import string
import sys
import pandas as pd
import joblib


def extract_features(hash_str: str) -> dict:
    """Extracting features from the hash string for the model"""
    hash_str = hash_str.lower()
    features = {"length": len(hash_str)}
    for ch in string.hexdigits.lower():
        features[f"count_{ch}"] = hash_str.count(ch)
    features["unique_chars"] = len(set(hash_str))

    return features


def load_model(model_path: str = '../models/hash_identifier_model.pkl'):
    """Load the trained model from disk"""

    try:
        model = joblib.load(model_path)
        return model
    except FileNotFoundError:
        print(f"Model file not found at {model_path}. Please train the model first.")
        sys.exit(1)


def predict_hash_algorithm(hash_str: str, model) -> str:
    """Predict the hash algorithm used for the input hash string"""
    features = extract_features(hash_str)
    X = pd.DataFrame([features])
    prediction = model.predict(X)[0]
    return prediction


def main():
    parser = argparse.ArgumentParser(description="Predict hash algorithm from a hash string.")
    parser.add_argument("--hash", type=str, help="Hash string to identify.")
    parser.add_argument("--model", type=str, default="../models/hash_identifier_model.pkl", help='Path to trained model.')
    args = parser.parse_args()

    model = load_model(args.model)
    prediction = predict_hash_algorithm(args.hash, model)
    print(f"Predicted algorithm: {prediction}")


if __name__ == "__main__":
    main()
