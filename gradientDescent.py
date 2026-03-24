import matplotlib.pyplot as plt
import numpy as np

#起始坐标
cur_x = 6
cur_y = (cur_x-1)**2 + 1
#学习率
eta = 0.05
#迭代次数
iter = 1000
#创建变量用于存储当前的导数
cur_df = None

#创建变量用于存储算法进行时的所有点的横纵坐标
all_x = []
all_y = []

#存储一开始的坐标到all_x和all_y中
all_x.append(cur_x)
all_y.append(cur_y)

#迭代1000次
for i in range(iter):
    #计算当前位置梯度
    cur_df = 2*cur_x - 2
    #更新cur_x到下一个位置
    cur_x = cur_x - eta*cur_df
    #更新下一个cur_x对应的cur_y
    cur_y = (cur_x-1)**2 + 1
    #将元素添加存储进list
    all_x.append(cur_x)
    all_y.append(cur_y)

#绘制曲线
x = np.linspace(-5, 7, 100)
y = (x-1)**2 + 1
plt.plot(x, y)
plt.axis([-7, 9, 0, 50])
plt.scatter(np.array(all_x), np.array(all_y), color='red')
plt.show()

print("all_x[-1]:",all_x[-1])
print("all_y[-1]",all_y[-1])
