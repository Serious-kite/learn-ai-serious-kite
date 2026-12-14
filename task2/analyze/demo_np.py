import numpy as np
#=====3.1=====
data_matrix = np.arange(0, 100, 1, dtype=float).reshape(10, 10)
print(data_matrix)
center = data_matrix[3:7,3:7]
print(center)
print(data_matrix[data_matrix>75])
data_matrix[data_matrix>75] = 0
print(data_matrix)
data_matrix = data_matrix.astype(float)#乘之前必须先转化为浮点
data_matrix*=0.8
print(data_matrix)
max_val = np.max(data_matrix)
flat_id = np.argmax(data_matrix)
row, col = np.unravel_index(flat_id, data_matrix.shape)

print(max_val, flat_id)        
print(f"第{row}行 第{col}列")    
print(data_matrix[row, col])    
#=====3.2=====
points_A = np.random.randint(0, 101, size=(5, 2))    
points_B = np.random.randint(0, 101, size=(8, 2)) 
diff = points_A[:,np.newaxis,:]-points_B[np.newaxis,:,:]
print(diff)
distance_matrix = np.sqrt((diff ** 2).sum(axis=2))
print(distance_matrix)
print(np.min(distance_matrix))
print(np.min(distance_matrix,axis=1))
label = distance_matrix < 20#标签
B_near = np.any(label, axis=0)
id = np.where(B_near)[0]#元组索引
print(id)
