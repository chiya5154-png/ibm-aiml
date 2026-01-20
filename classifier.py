from sklearn.tree import DecisionTreeClassifier

def train_classifier():
    X = [
        [0.01, 60],
        [0.2, 140],
        [0.1, 90]
    ]
    y = ["background", "sudden", "continuous"]

    model = DecisionTreeClassifier()
    model.fit(X, y)
    return model
