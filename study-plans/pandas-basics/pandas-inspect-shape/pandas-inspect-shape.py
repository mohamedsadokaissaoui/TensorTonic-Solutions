import pandas as pd

def inspect_dataframe(data: dict) -> dict:
    """
    Returns rows, cols, columns, dtypes, and total_values in a dictionary.
    """
    a={}
    b=pd.DataFrame(data)
    a["rows"]=b.shape[0]
    a["cols"]=b.shape[1]
    a["columns"]=[]
    for k in b:
        a["columns"].append(k)
    
    a["dtypes"] = b.dtypes.astype(str).to_dict()
    
        
    print((a["columns"]))
    a["total_values"]=b.size
    return a
