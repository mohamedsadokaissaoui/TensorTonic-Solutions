import pandas as pd

def create_dataframe(data: dict) -> dict:
    """
    Returns a dictionary with data, shape [rows, columns], and ordered column names.
    """
    a=pd.DataFrame(data)
    f={"data":data,"shape":[a.shape[0],a.shape[1]]}
    l=[]
    for column in a.columns:
        l.append(column)
    f["columns"]=l
    return f
