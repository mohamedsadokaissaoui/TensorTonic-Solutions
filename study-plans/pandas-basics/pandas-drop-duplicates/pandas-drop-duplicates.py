import pandas as pd

def drop_duplicates(data: dict) -> list:
    """
    Returns [rows_before, rows_after, cleaned_data], with integer counts and a dictionary of lists.
    """
    df=pd.DataFrame(data)
    cleaned_data=df.drop_duplicates(keep='first')
    rows_before=df.shape[0]
    rows_after=cleaned_data.shape[0] 

    cleaned_data=cleaned_data.to_dict("list")
    return [rows_before,rows_after,cleaned_data]
    