import pandas as pd

def data_types_overview(data: dict) -> dict:
    """
    Returns a dictionary with dtypes, type_counts, and num_columns.
    """
    a={}
    b=pd.DataFrame(data)

    a["dtypes"]=b.dtypes.astype(str).to_dict()
    
    a["type_counts"] = b.dtypes.astype(str).value_counts().to_dict()
    a["num_columns"] = b.shape[1]
    return a
