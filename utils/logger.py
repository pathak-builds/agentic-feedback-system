import pandas as pd
import os


def log_processing(data):
    file_path = "output/processing_log.csv"

    df = pd.DataFrame([data])

    if os.path.exists(file_path):
        df.to_csv(file_path, mode='a', header=False, index=False)
    else:
        df.to_csv(file_path, index=False)