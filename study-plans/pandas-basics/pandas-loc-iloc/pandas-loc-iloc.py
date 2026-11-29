import pandas as pd

def iloc_selection(data: dict, row: int, col: int) -> list:
    """
    Returns [element, row_values, col_values], with both value sequences as lists.
    """
    
    b=pd.DataFrame(data)
    a = [b.iloc[row, col]]
    a.append(b.iloc[row].tolist())
    a.append(b.iloc[:, col].tolist())

    return a
    
    
