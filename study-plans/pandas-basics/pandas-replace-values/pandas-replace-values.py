import pandas as pd

def replace_values(data: dict, column: str, old_val: object, new_val: object) -> dict:
    df = pd.DataFrame(data)

    count = int((df[column] == old_val).sum())

    df[column] = df[column].replace(old_val, new_val)

    a = df.to_dict(orient="list")

    return {"data": a, "count": count}