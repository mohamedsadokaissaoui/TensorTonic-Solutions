import pandas as pd

def head_tail(data: dict, n: int) -> dict:
    """
    Returns head and tail as dictionaries mapping columns to value lists.
    """
    a={}
    b=pd.DataFrame(data)


    a["head"]=b.head(n).to_dict(orient="list")
    a["tail"] = b.tail(n).to_dict(orient="list")
    


    
    return a
