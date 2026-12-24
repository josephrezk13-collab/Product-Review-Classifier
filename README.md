# Product Review Classifier

Run locally in Jupyter. Install dependencies if needed:

```powershell
python -m pip install notebook pandas numpy scipy matplotlib seaborn scikit-learn==1.10.0 imbalanced-learn==0.14.2 joblib cloudpickle
python -m notebook "Product Review Classifier.ipynb"
```

The first 45 cells retain the team workflow, with local paths replacing hosted access.
Run the notebook in order from this project directory. Persons 5, 6 and 7 follow the original sections.
After the last cell creates `models/review_model.joblib`, run `python app.py`.

The original training and validation approach is preserved for Persons 1 through 4.
