import math
import torch
import torch.nn.functional as F

def vit_attention(x: list, W_qkv: list, b_qkv: list, W_o: list, b_o: list, num_heads: int) -> list:
    x = torch.tensor(x, dtype=torch.float64)
    W_qkv = torch.tensor(W_qkv, dtype=torch.float64)
    b_qkv = torch.tensor(b_qkv, dtype=torch.float64)
    W_o = torch.tensor(W_o, dtype=torch.float64)
    b_o = torch.tensor(b_o, dtype=torch.float64)

    B, N, D = x.shape
    h = num_heads
    d_h = D // h

    qkv = x @ W_qkv + b_qkv
    Q, K, V = qkv[..., :D], qkv[..., D:2 * D], qkv[..., 2 * D:]

    Q = Q.view(B, N, h, d_h).permute(0, 2, 1, 3)
    K = K.view(B, N, h, d_h).permute(0, 2, 1, 3)
    V = V.view(B, N, h, d_h).permute(0, 2, 1, 3)

    scores = Q @ K.transpose(-2, -1) / math.sqrt(d_h)
    attn = F.softmax(scores, dim=-1)
    ctx = attn @ V

    ctx = ctx.permute(0, 2, 1, 3).contiguous().view(B, N, D)
    out = ctx @ W_o + b_o

    return [[[round(float(value), 4) for value in token] for token in batch] for batch in out.tolist()]