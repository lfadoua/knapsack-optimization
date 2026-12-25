# Knapsack Optimization

A small French-language Streamlit app for comparing two knapsack variants:

- **0/1 knapsack**, solved with dynamic programming.
- **Fractional knapsack**, solved with a value-to-weight greedy strategy.

## Run locally

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
python -m pip install -e .
streamlit run main.py
```

Enter a capacity and item values/weights in the app, then select a solution method.
