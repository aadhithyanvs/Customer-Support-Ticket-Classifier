# Customer Support Ticket Classifier API

## Requirements

Python 3.10+ and the project dependencies installed from the notebook.

## Run the API

Open a terminal in the `Week3_Day5_Second Half` folder and run:

```bash
python -m uvicorn api.main:app --reload
```

The API loads `category_model.pkl` and `priority_model.pkl` once at startup from the Part 1 `models` folder.

## Endpoints

### Health check

```bash
curl http://127.0.0.1:8000/health
```

### Predict one ticket

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d "{\"text\":\"I was charged twice\"}"
```

Response fields: `category`, `priority`, and `confidence`. Confidence is the average of the highest predicted class probabilities from the category and priority models.

### Predict a batch (bonus)

```bash
curl -X POST http://127.0.0.1:8000/predict-batch -H "Content-Type: application/json" -d "{\"tickets\":[{\"text\":\"I was charged twice\"},{\"text\":\"My package is late\"}]}"
```

Empty or whitespace-only ticket text returns HTTP 422.

## Run tests

From the `Week3_Day5_Second Half` folder:

```bash
python -m pytest -q
```
