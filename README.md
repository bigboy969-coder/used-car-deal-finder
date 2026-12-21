## Data contract

### Input: `POST /predict`

| Field | Type | Rules |
|---|---|---|
| `year` | integer | 4 digits, e.g. 2018 |
| `make` | string | lowercase, e.g. "honda" |
| `model` | string | lowercase, e.g. "civic" |
| `mileage` | integer | miles, 0 or more |

```json
{ "year": 2018, "make": "honda", "model": "civic", "mileage": 60000 }
```

### Output

`predicted_price`: US dollars.

```json
{ "predicted_price": 15200 }
```

### Errors

- Missing or wrong-type field: `422`
- Make or model not seen in training: `404`

Changes to this contract need a heads-up.
