import csv
import sys

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import Perceptron
from sklearn import svm

TEST_SIZE = 0.5
NULL_VALUE = 0


def main():

    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python shopping.py data")

    # Load data from spreadsheet and split into train and test sets
    evidence, labels = load_data(sys.argv[1])
    X_train, X_test, y_train, y_test = train_test_split(
        evidence, labels, test_size=TEST_SIZE
    )

    # Train model and make predictions
    model = train_model(X_train, y_train)
    predictions = model.predict(X_test)
    sensitivity, specificity = evaluate(y_test, predictions)

    # Print results
    print(f"Correct: {(y_test == predictions).sum()}")
    print(f"Incorrect: {(y_test != predictions).sum()}")
    print(f"True Positive Rate: {100 * sensitivity:.2f}%")
    print(f"True Negative Rate: {100 * specificity:.2f}%")


def load_data(filename):
    """
    Load shopping data from a CSV file `filename` and convert into a list of
    evidence lists and a list of labels. Return a tuple (evidence, labels).

    evidence should be a list of lists, where each list contains the
    following values, in order:
        - Administrative, an integer
        - Administrative_Duration, a floating point number
        - Informational, an integer
        - Informational_Duration, a floating point number
        - ProductRelated, an integer
        - ProductRelated_Duration, a floating point number
        - BounceRates, a floating point number
        - ExitRates, a floating point number
        - PageValues, a floating point number
        - SpecialDay, a floating point number
        - Month, an index from 0 (January) to 11 (December)
        - OperatingSystems, an integer
        - Browser, an integer
        - Region, an integer
        - TrafficType, an integer
        - VisitorType, an integer 0 (not returning) or 1 (returning)
        - Weekend, an integer 0 (if false) or 1 (if true)

    labels should be the corresponding list of labels, where each label
    is 1 if Revenue is true, and 0 otherwise.
    """
    string_to_numeric_map = {
        "false": 0,
        "true": 1,
        "new_visitor": 0,
        "returning_visitor": 1,
        "other": 0,  # Treat "Other" as not returning (0)
        "jan": 0,
        "feb": 1,
        "mar": 2,
        "apr": 3,
        "may": 4,
        "june": 5,
        "jul": 6,
        "aug": 7,
        "sep": 8,
        "oct": 9,
        "nov": 10,
        "dec": 11,
    }
    
    # List of the actual functions to call on each colum is more direct than using a list of strings for types
    converters = [
        int,
        float,
        int,
        float,
        int,
        float,
        float,
        float,
        float,
        float,
        lambda val: string_to_numeric_map[val.lower()],  # convert month
        int,
        int,
        int,
        int,
        lambda val: string_to_numeric_map[val.lower()],  # convert visitorType
        lambda val: string_to_numeric_map[val.lower()],  # convert weekend
        lambda val: string_to_numeric_map[val.lower()]   # convert weekend
    ]

    evidence = []
    labels = []

    with open(filename, newline='') as csvfile:
        reader = csv.reader(csvfile)
        next(reader)

        for i, row in enumerate(reader):
            try:
                # Use a list comprehension and zip to apply all converters at once
                evidence_row = [
                    conv(value)
                    for conv, value in zip(converters, row[:-1])
                ]
                evidence.append(evidence_row)

                # label is always the last value
                label = converters[-1](row[-1].lower())
                labels.append(label)

            except (ValueError, KeyError, IndexError) as e:
                # Catch specific, expected errors and give a helpful message
                print(f"Warning: Skipping malformed row with index {i}. Reason: {e}")

    return (evidence, labels)


def train_model(evidence, labels):
    """
    Given a list of evidence lists and a list of labels, return a
    fitted k-nearest neighbor model (k=1) trained on the data.
    """
    model = KNeighborsClassifier(n_neighbors=1)
    # model = Perceptron()
    # model = svm.SVC()
    model.fit(evidence, labels)
    
    # EXTRA code to visualize magnitude in case of svc 
    # def plot_coefficients(model, feature_names):
    #     import numpy as np
    #     import matplotlib
    #     import matplotlib.pyplot as plt
    #     matplotlib.use("TkAgg")  # or "Qt5Agg"
    #     coef = model.coef_[0]
    #     idx = np.argsort(np.abs(coef))[::-1]  # sort by importance
    #     plt.bar(range(len(coef)), coef[idx])
    #     plt.xticks(range(len(coef)), [feature_names[i] for i in idx], rotation=90)
    #     plt.title("Feature Importance (Linear Model)")
    #     plt.show()
    #     return
    # feature_names = [
    #     "Administrative", "Administrative_Duration", "Informational", "Informational_Duration",
    #     "ProductRelated", "ProductRelated_Duration", "BounceRates", "ExitRates", "PageValues",
    #     "SpecialDay", "Month", "OperatingSystems", "Browser", "Region", "TrafficType",
    #     "VisitorType", "Weekend"
    # ]
    # plot_coefficients(model, feature_names)
    
    return model


def evaluate(labels, predictions):
    """
    Given a list of actual labels and a list of predicted labels,
    return a tuple (sensitivity, specificity).

    Assume each label is either a 1 (positive) or 0 (negative).

    `sensitivity` should be a floating-point value from 0 to 1
    representing the "true positive rate": the proportion of
    actual positive labels that were accurately identified.

    `specificity` should be a floating-point value from 0 to 1
    representing the "true negative rate": the proportion of
    actual negative labels that were accurately identified.
    """
    actual_negative = 0
    actual_positive = 0
    predicited_negative = 0
    predicited_positive = 0
    for a, b in zip(labels, predictions):
        if a == 1:
            actual_positive += 1
            if b == 1:
                predicited_positive += 1
        elif a == 0:
            actual_negative += 1
            if b == 0:
                predicited_negative += 1
    sensitivity = float(predicited_positive)/actual_positive
    specifity = float(predicited_negative/actual_negative)
    return (sensitivity, specifity)


if __name__ == "__main__":
    main()
