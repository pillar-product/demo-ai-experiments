# Models

Pre-trained model artifacts for internal use.

## sentiment_model.pkl

Sentiment analysis model trained on customer feedback data from Q1-Q3 2024.
Fine-tuned from `distilbert-base-uncased` on 50k labeled feedback entries.

**Usage:**
```python
import pickle
with open("sentiment_model.pkl", "rb") as f:
    model = pickle.load(f)
prediction = model.predict(["Great product, very satisfied"])
```

**Note:** Uses pickle format for compatibility with legacy pipeline. Consider migrating to safetensors.
