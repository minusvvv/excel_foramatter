
import pandas as pd


def read_file(file):

    filename = file.name.lower()

    if filename.endswith(".csv"):
        df = pd.read_csv(file, dtype=str)

    elif filename.endswith((".xlsx", ".xls")):
        df = pd.read_excel(file, dtype=str)

    else:
        raise ValueError("Unsupported file format")

    return df
