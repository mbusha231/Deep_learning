import pandas as pd
from sklearn.datasets import load_breast_cancer

def load_data(data):
    data = load_breast_cancer
    X = pd.Dataframe(data['data'], columns=data['feature_names'])
    y = data.target
    return data