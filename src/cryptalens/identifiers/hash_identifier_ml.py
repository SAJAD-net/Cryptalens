import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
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


def prepare_features(df: pd.DataFrame):
    features = df['hash'].apply(extract_features)
    X = pd.DataFrame(features.tolist())
    y = df['algorithm']
    return X, y


def train_model(X, y, test_size=0.2, random_state=42):
    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, startify=y)

    # Train classifier
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Predict & evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)

    return model, acc, report


def save_model(model, path):
    joblib.dump(model, path)


def load_model(path):
    return joblib.load(path)


def predict(model, hash_str: str):
    features = extract_features(hash_str)
    X = pd.DataFrame([features])
    return model.predict(X)[0]
