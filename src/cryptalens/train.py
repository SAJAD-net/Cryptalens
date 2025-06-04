#!/usr/bin/env python3

import os
import pandas as pd
from identifiers import hash_identifier_ml as him

DATA_PATH = "../../data/hashes_dataset.csv"
MODEL_PATH = "../../models/hash_identifier_model.pkl"


def main():
    """Train and saving the model"""
    # Loading data
    print("Loading data...")
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df)} samples")

    # Preparing features
    print("Preparing features...")
    X, y = him.prepare_features(df)

    # Training the model
    print("Training model...")
    model, acc, report = him.train_model(X, y)

    print(f"Training complete! Accuracy: {acc:.4f}")
    print("Classification report:")
    print(report)

    # Saving the model
    print(f"Saving model to {MODEL_PATH}...")
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    him.save_model(model, MODEL_PATH)
    print("Model saved!")


if __name__ == "__main__":
    main()
