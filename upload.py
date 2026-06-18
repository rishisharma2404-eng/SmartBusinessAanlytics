import pandas as pd


def upload_file(file):

    df = pd.read_csv(file)

    return df