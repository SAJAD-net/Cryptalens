import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import string
import joblib


# Feature extraction function
def extract_features(hash_str):
    hash_str = hash_str.lower()
    features = {}

    # Length
    features["length"] = len(hash_str)

    # Count of hex digits (0-9 a-f)
    hex_chars = string.hexdigits.lower()
    for ch in hex_chars:
        features[f"count_{ch}"] = hash_str.count(ch)

    # Number of unique characters
    features["unique_chars"] = len(set(hash_str))

    return features


def main():
    data = pd.read_csv("../../../data/hashes_dataset.csv")
    df = pd.DataFrame(data, columns=["hash", "algorithm"])

    # Extract features for dataset
    X = pd.DataFrame([extract_features(h) for h in df["hash"]])
    y = df["algorithm"]

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    # Train classifier
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)

    # Predict & evaluate
    y_pred = clf.predict(X_test)
    print(classification_report(y_test, y_pred))

    joblib.dump(clf, "hash_identifier_model.pkl")
    print("Model saved as hash_identifier_model.pkl")


if __name__ == "__main__":
    main()
