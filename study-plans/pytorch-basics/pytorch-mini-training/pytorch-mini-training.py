import torch
import torch.nn as nn

def train_epoch(model: nn.Module, dataloader: torch.utils.data.DataLoader, criterion: nn.Module, optimizer: torch.optim.Optimizer) -> float:
    """
    Returns the mean batch loss as a Python float.
    """
    model.train()
    Loss=0  
    n=len(dataloader)
    for x_b , y_b in dataloader :
        # Clears gradients from the previous iteration
        optimizer.zero_grad()
        # transfer data to cpu 
        # forward pass 
        output=model(x_b)
        # compute the loss function 
        L_b=criterion(output,y_b)
        # sum the loss over the number of batchs 
        Loss+=L_b.item()
        # compute the gradient ( by doing backward propagation )
        L_b.backward()
        # update the parameters of the model ( using optimizer )
        optimizer.step()

    return Loss / n 
