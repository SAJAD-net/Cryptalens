# src/cryptalens/predict.py

import sys
import argparse
from identifiers import hash_identifier_ml as him

MODEL_PATH = "../../models/hash_identifier_model.pkl"


def main():
    parser = argparse.ArgumentParser(description="Predict hash algorithm")
    parser.add_argument("--hash", type=str, help="Hash string to identify")
    parser.add_argument("--model", type=str, default=MODEL_PATH, help="Path to trained model")
    args = parser.parse_args()

    try:
        model = him.load_model(args.model)
    except FileNotFoundError:
        print(f"Model not found at {args.model}. Please run training first.")
        sys.exit(1)

    result = him.predict(model, args.hash)
    print(f"Predicted algorithm: {result}")


if __name__ == "__main__":
    main()

