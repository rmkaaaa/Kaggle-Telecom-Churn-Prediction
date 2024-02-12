import pandas as pd

sample = pd.read_csv('sample.csv')
pred = pd.read_csv('submission.csv')
assert pred.columns.equals(sample.columns)
assert pred.id.is_unique and pred.id.equals(sample.id)
assert pred.iloc[:, 1].between(0, 1).all()
assert pred.churn_probability.isin([0, 1]).all()
print(len(pred), 'predictions checked')
