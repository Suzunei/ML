import torch

#创建了值为[4.]的张量，并标记此张量，让autograd引擎追踪记录后续涉及该张量的计算操作，并准备求梯度
x = torch.tensor([4.],dtype=torch.float32,requires_grad=True)
#创建函数映射
y = (x-1)**2 + 1
#反向传播，计算出绑定的前一个张量的梯度，也就是x关于y的导数，记录在x.grad中
y.backward()


print(x.grad)
