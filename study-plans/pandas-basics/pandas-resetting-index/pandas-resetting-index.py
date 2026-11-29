import pandas as pd

def reset_index_demo(data: dict, index_col: str) -> list:
    """
    Returns [columns_before_reset, columns_after_reset], both lists of strings.
    """
    a=pd.DataFrame(data)
    a=a.set_index(index_col)
    b=[a.columns.to_list()]
    a=a.reset_index()
    b.append(a.columns.to_list())
    return b