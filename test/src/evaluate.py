from data import load_data
from preprocessing import data_process
from train import data_split
from train import data_scaling
from model import data_model
from sklearn.metrics import confusion_matrix

def data_metrics(y_test, pred):
    cm = confusion_matrix(y_test, pred)
    print("Confusion metrics: ", cm)
    return cm
    

