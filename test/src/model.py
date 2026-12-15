from data import load_data
from preprocessing import data_process
from train import data_split
from train import data_scaling
from sklearn.tree import DecisionTreeClassifier

def data_model(X_train, X_test, y_train, y_test):
    model = DecisionTreeClassifier()
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(pred)
    return pred

