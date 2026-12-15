from data import load_data


def data_process(data):
    missing_values = data.isnull().sum()
    print(missing_values)
    data['diagnosis'] = data['diagnosis'].map({'M':1, 'B':0})
    return data


    

