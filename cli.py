"""Classify a waste image from the command line."""
import argparse

from src.classifier import WasteClassifier
from src.suggestions import suggest


def main():
    parser = argparse.ArgumentParser(description="Identify waste and how to sort it")
    parser.add_argument("image")
    args = parser.parse_args()
    category, confidence = WasteClassifier().predict(args.image)
    print(f"{category} ({confidence:.2f}): {suggest(category, confidence)}")


if __name__ == "__main__":
    main()
