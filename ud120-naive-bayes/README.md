# Udacity ud120: Naive Bayes Email Classification

My first machine learning mini-project from Udacity's Intro to Machine Learning course. I trained a Gaussian Naive Bayes classifier to predict whether preprocessed Enron emails were written by Sara or Chris.

## Results from my run

- **Accuracy:** 0.9733 (about 97.33%)
- **Training time:** 1.39 seconds
- **Prediction time:** 0.237 seconds

Prediction was faster in this run. Timings vary by computer and run.

## What the code does

1. Uses Udacity's `email_preprocess.py` helper to prepare features and split the emails into training and test sets.
2. Fits a `GaussianNB` classifier on the training features and labels.
3. Predicts authors for the held-out test emails.
4. Reports elapsed training and prediction time and test accuracy.

## Run with the Udacity starter files

This folder contains my classifier script. It depends on the `tools/email_preprocess.py` helper and dataset from [Udacity's ud120-projects repository](https://github.com/udacity/ud120-projects); those files and the downloaded dataset are not included here.

1. Set up the Udacity starter project and install its requirements.
2. Copy `nb_author_id.py` into the starter project's `naive_bayes` folder.
3. From that `naive_bayes` folder, run:

```powershell
python .\\nb_author_id.py
```

## What I learned

Text has to be represented as numeric features before a classifier can use it. Training fits a model to examples with known labels; prediction applies that model to new examples. The test score gives a useful estimate of performance on held-out data, but doesn't guarantee the same accuracy on other emails.
