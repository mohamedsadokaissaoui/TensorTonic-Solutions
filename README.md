# TensorTonic Solutions

Welcome to my TensorTonic solutions repository!

Here you'll find my solutions to various machine learning and deep learning problems from [TensorTonic](https://tensortonic.com).

## What is TensorTonic?

TensorTonic is a platform where you can implement core algorithms of Machine Learning from scratch.

This repository contains my personal solutions to these problems, automatically synchronized from the platform.

<!-- tensortonic:start -->
# mohamed sadek's TensorTonic Solutions

Verified machine learning implementations completed on [TensorTonic](https://www.tensortonic.com/?utm_source=github&utm_medium=community&utm_campaign=solutions).

<p align="center">
  <img src="https://www.tensortonic.com/api/badge/m_issaaoui1.svg" alt="TensorTonic Verified Solutions" width="100%" />
</p>

| Problem | Description |
|---|---|
| [Run Reverse-Mode Autodiff](https://www.tensortonic.com/problems/autograd-l05-reverse-mode-autodiff?utm_source=github&utm_medium=community&utm_campaign=solutions) | Run reverse-mode autodiff over a scalar tree containing leaves and add, multiply, or tanh operations. |
| [Evaluate a Dense Layer](https://www.tensortonic.com/problems/autograd-l07-dense-layer-forward?utm_source=github&utm_medium=community&utm_campaign=solutions) | Evaluate a PyTorch layer of independent scalar neurons sharing one input vector, with optional elementwise tanh. |
| [ViT Multi-Head Self-Attention](https://www.tensortonic.com/problems/cv-vit-attention-block?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement Vision Transformer multi-head self-attention with combined QKV projection, scaled softmax, and output projection. |
| [Min of Array](https://www.tensortonic.com/problems/min-of-array?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a multi-block CUDA minimum reduction that combines block-local minima into one scalar output. |
| [Arange and Linspace](https://www.tensortonic.com/problems/numpy-arange-linspace?utm_source=github&utm_medium=community&utm_campaign=solutions) | Generate a one-dimensional NumPy sequence using either step-based arange or count-based linspace semantics. |
| [Create Arrays from Lists](https://www.tensortonic.com/problems/numpy-create-array?utm_source=github&utm_medium=community&utm_campaign=solutions) | Convert a rectangular Python list of lists into a two-dimensional NumPy float64 array. |
| [Zeros and Ones](https://www.tensortonic.com/problems/numpy-zeros-ones?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a two-dimensional float64 NumPy array of a requested shape filled entirely with zeros or ones. |
| [Aggregation Functions](https://www.tensortonic.com/problems/pandas-aggregation-functions?utm_source=github&utm_medium=community&utm_campaign=solutions) | Apply the requested aggregations to one numeric column and return each function’s results by group. |
| [Boolean Indexing](https://www.tensortonic.com/problems/pandas-boolean-indexing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Keep rows where a named column exceeds a threshold. Return the matching rows as column lists and count how many rows matched. |
| [Change Data Types](https://www.tensortonic.com/problems/pandas-change-dtypes?utm_source=github&utm_medium=community&utm_campaign=solutions) | Convert a pandas column and report its values along with each column’s dtype before and after conversion. |
| [Column Selection](https://www.tensortonic.com/problems/pandas-column-selection?utm_source=github&utm_medium=community&utm_campaign=solutions) | Select a named pandas column and return its values in row order along with the length of the list. |
| [Concatenate DataFrames](https://www.tensortonic.com/problems/pandas-concatenate-dataframes?utm_source=github&utm_medium=community&utm_campaign=solutions) | Stack pandas tables vertically, aligning columns by name. Return the combined shape and a dictionary of column lists. |
| [Data Types Overview](https://www.tensortonic.com/problems/pandas-data-types?utm_source=github&utm_medium=community&utm_campaign=solutions) | Report each pandas column’s inferred data type, the number of columns of each type and the total column count. |
| [Drop Duplicates](https://www.tensortonic.com/problems/pandas-drop-duplicates?utm_source=github&utm_medium=community&utm_campaign=solutions) | Keep the first occurrence of each distinct row and return the row counts before and after deduplication along with the retained column lists. |
| [GroupBy Basics](https://www.tensortonic.com/problems/pandas-groupby-basics?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a DataFrame and compute the sum, mean, and count of the value column for each group. |
| [Handle Missing Values](https://www.tensortonic.com/problems/pandas-handle-missing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a pandas DataFrame, count missing entries per column, and replace every null with a supplied fill value. |
| [Head and Tail Operations](https://www.tensortonic.com/problems/pandas-head-tail?utm_source=github&utm_medium=community&utm_campaign=solutions) | Return the first and last n rows of a pandas DataFrame as two dictionaries of column lists. Keep the original row order even when the selections overlap. |
| [Inspect DataFrame Shape](https://www.tensortonic.com/problems/pandas-inspect-shape?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a DataFrame and return its structural properties: row count, column count, column names, data types, and total number of values. |
| [Select by Position with iloc](https://www.tensortonic.com/problems/pandas-loc-iloc?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a DataFrame and use positional indexing to extract: the single element, the full row, and the full column. |
| [Melt Wide to Long](https://www.tensortonic.com/problems/pandas-melt-wide-to-long?utm_source=github&utm_medium=community&utm_campaign=solutions) | Reshape a pandas DataFrame from wide to long format using selected identifier and value columns. |
| [Merge DataFrames](https://www.tensortonic.com/problems/pandas-merge-dataframes?utm_source=github&utm_medium=community&utm_campaign=solutions) | Use two dictionaries of column data and a key column present in both, create two DataFrames and merge them on the key column using a specified join type. |
| [Multi-Column Selection](https://www.tensortonic.com/problems/pandas-multi-column-selection?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create a pandas DataFrame and select an ordered subset of named columns without changing row order. |
| [Pivot Tables](https://www.tensortonic.com/problems/pandas-pivot-tables?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build a pandas pivot table with selected index, columns, values, aggregation, and zero-filled missing combinations. |
| [Create DataFrame from Dict](https://www.tensortonic.com/problems/pandas-read-csv?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build a pandas DataFrame and return its column lists, shape and ordered column names. |
| [Rename Columns](https://www.tensortonic.com/problems/pandas-rename-columns?utm_source=github&utm_medium=community&utm_campaign=solutions) | Rename pandas columns using a mapping and return the resulting column lists. If names collide, keep the last column’s values. |
| [Replace Values](https://www.tensortonic.com/problems/pandas-replace-values?utm_source=github&utm_medium=community&utm_campaign=solutions) | Replace exact matches in one pandas column and return the updated column lists along with the number of original matches. |
| [Resetting Index](https://www.tensortonic.com/problems/pandas-resetting-index?utm_source=github&utm_medium=community&utm_campaign=solutions) | Set and reset a pandas index, then return the original labels, restored columns and new row numbers. |
| [Setting Index](https://www.tensortonic.com/problems/pandas-setting-index?utm_source=github&utm_medium=community&utm_campaign=solutions) | Set a pandas column as the row index and return the index labels, remaining column names and their value lists. |
| [Mini Training Loop](https://www.tensortonic.com/problems/pytorch-mini-training?utm_source=github&utm_medium=community&utm_campaign=solutions) | Run one complete PyTorch training epoch over a DataLoader and return the mean batch loss. |
| [Tensor Factory](https://www.tensortonic.com/problems/pytorch-tensor-creation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Create PyTorch tensors with zeros, ones, or a constant fill value using the requested shape and dtype. |
| [Discounted Returns](https://www.tensortonic.com/problems/rl-discounted-returns?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute reverse-time discounted returns from a reward sequence using a configurable discount factor and terminal bootstrap. |
| [Implement Sigmoid in NumPy](https://www.tensortonic.com/problems/sigmoid-numpy?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized sigmoid activation in NumPy for scalars, lists, vectors, and matrices, including large positive and negative inputs. |
| [Softmax](https://www.tensortonic.com/problems/softmax?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement numerically stable CUDA softmax over a vector using global maximum and normalization reductions. |
| [Vector Addition](https://www.tensortonic.com/problems/vector-addition?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement bounds-checked pointwise vector addition in CUDA with one thread per output element. |
| [WordPiece Tokenization](https://www.tensortonic.com/research/bert/bert-wordpiece?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement BERT WordPiece tokenization with greedy longest-match subwords, continuation prefixes, and unknown-token fallback. |

View my verified ML profile: [TensorTonic profile](https://www.tensortonic.com/profile/m_issaaoui1?utm_source=github&utm_medium=community&utm_campaign=solutions)
<!-- tensortonic:end -->
