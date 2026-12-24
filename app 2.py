from pathlib import Path
import re
import tkinter as tk
from tkinter import ttk

import joblib


def load_model():
    path = Path(__file__).with_name("models") / "review_model.joblib"
    return joblib.load(path)


def predict_review(pipeline, text):
    text = text.strip()
    if not re.search(r"\w", text):
        raise ValueError("Enter a review with at least one word.")
    return pipeline.predict([text])[0]


def build_window(root, bundle):
    root.title("Product Review Classifier")
    root.geometry("620x380")
    root.minsize(450, 320)
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)

    frame = ttk.Frame(root, padding=24)
    frame.grid(sticky="nsew")
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(2, weight=1)
    ttk.Label(frame, text="Product Review Classifier", font=("Segoe UI", 19, "bold")).grid(sticky="w")
    ttk.Label(frame, text="Enter an English clothing review.").grid(sticky="w", pady=(6, 10))
    review = tk.Text(frame, height=7, wrap="word", font=("Segoe UI", 11), padx=8, pady=8)
    review.grid(sticky="nsew")
    result = tk.StringVar(value="")

    def classify():
        try:
            sentiment = predict_review(bundle["pipeline"], review.get("1.0", "end-1c"))
        except ValueError as error:
            result.set(str(error))
        else:
            result.set(f"Predicted sentiment: {sentiment}")

    button = ttk.Button(frame, text="Classify review", command=classify)
    button.grid(sticky="w", pady=10)
    ttk.Label(frame, textvariable=result, font=("Segoe UI", 12, "bold")).grid(sticky="w")
    ttk.Label(frame, text=bundle["name"]).grid(sticky="w", pady=(8, 0))
    review.focus_set()

def main():
    bundle = load_model()
    root = tk.Tk()
    build_window(root, bundle)
    root.mainloop()


if __name__ == "__main__":
    main()
