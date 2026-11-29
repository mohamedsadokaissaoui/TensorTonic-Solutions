import pandas as pd

def set_index_column(data: dict, index_col: str) -> dict:
    """
    Returns index_values and columns as lists, plus data as a dictionary of lists.
    """
    a={}
    b=pd.DataFrame(data)
    a["index_values"]=b[index_col].to_list()
    b=b.set_index(index_col)
    a["columns"]=b.columns.to_list()
    a["data"]=b.to_dict("list")
    
    return a
