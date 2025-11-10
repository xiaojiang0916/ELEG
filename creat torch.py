import torch
# A=torch.Tensor([[1,2],[3,4]])
# print(A)
# print(A.type())
device=torch.device('cuda')
a=torch.tensor([2,2],device=device)
print(a)