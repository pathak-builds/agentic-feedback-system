import pandas as pd


def generate_metrics(total, bugs, features, praise, spam):
    metrics = {
        "Total": [total],
        "Bugs": [bugs],
        "Feature Requests": [features],
        "Praise": [praise],
        "Spam": [spam]
    }

    df = pd.DataFrame(metrics)
    df.to_csv("output/metrics.csv", index=False)
    