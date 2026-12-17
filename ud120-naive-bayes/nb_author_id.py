#!/usr/bin/env python3
"""Classify preprocessed Enron emails by author with Gaussian Naive Bayes.

Copy this file into the naive_bayes folder of the Udacity ud120-projects
starter repository. It uses that repository's tools/email_preprocess.py.
"""

import sys
from time import time

sys.path.append("../tools/")
from email_preprocess import preprocess
from sklearn.naive_bayes import GaussianNB


features_train, features_test, labels_train, labels_test = preprocess()

clf = GaussianNB()

t0 = time()
clf.fit(features_train, labels_train)
print("training time:", round(time() - t0, 3), "s")

t0 = time()
pred = clf.predict(features_test)
print("prediction time:", round(time() - t0, 3), "s")

print("accuracy:", clf.score(features_test, labels_test))
