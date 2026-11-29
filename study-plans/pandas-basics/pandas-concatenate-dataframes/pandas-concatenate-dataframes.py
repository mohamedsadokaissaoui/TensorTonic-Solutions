import pandas as pd

def concat_dataframes(dfs: list) -> list:
    """
    Returns [shape, data], with shape [rows, columns] and data a dictionary of lists.
    """
    frames = [pd.DataFrame(d) for d in dfs]
    result = pd.concat(frames, ignore_index=True)
    return [list(result.shape), result.to_dict("list")]