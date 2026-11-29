import pandas as pd

def boolean_filter(data: dict, column: str, threshold: float) -> dict:
    b = pd.DataFrame(data)
    a = {}

    filtered = b[b[column] > threshold]

    a["filtered_data"] = filtered.to_dict(orient="list")
    a["count"] = len(filtered)

    return a