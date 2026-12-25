import torch 
import torch.nn as nn
import torch.nn.functional as F
import math



#SUPPLEMENTARY FUNCTIONS
 #TRANSPOSE - USED IN DOT PRODUCT 
def compute_transpose(tensor):
    transpose_tensor = []
    for i in range(tensor.shape[1]):
          row=[]
          for j in range(tensor.shape[0]):
             row.append(tensor[j][i])
          transpose_tensor.append(torch.stack(row))    
    return torch.stack(transpose_tensor)

#DOT PRODUCT- USED IN QKV VECTORS
def compute_dot(q,k):
   
   
   new_tensor=[]
   for i in range(q.shape[0]):
        row=[]
        for j in range(k.shape[1]):
            dp=0
            for x in range(q.shape[1]):
                dp+=q[i][x]*k[x][j]
            row.append(dp)
        new_tensor.append(torch.stack(row))

   return torch.stack(new_tensor)


#SOFTMAX- SIMPLIFIES A RANGE OF VALUES INA VECTOR SUCH THAT 
def compute_softmax(v):
    FINAL_MATRIX=[]
    for i in range(v.shape[0]):
       sum_=0
       softmax_v=[]
       for j in range(v.shape[1]):
        sum_+=torch.exp(v[i][j])
        
       for j in range(v.shape[1]):
        softmax_v.append(torch.exp(v[i][j])/sum_)
       FINAL_MATRIX.append(torch.stack(softmax_v))
    return  torch.stack(FINAL_MATRIX)
   #GREATER VA;UES ARE AS CLOSE TO 1 AAND SMALLER TO 0

def ATTENTION(q,k,v):
   k_t=compute_transpose(k)
   soft_max_v=compute_softmax(compute_dot(q,k_t)/math.sqrt(k.shape[-1]))
   attention=compute_dot(soft_max_v,v)
   return attention

q = torch.randn(3, 4)
k = torch.randn(3, 4)
v = torch.randn(3, 4)

output = ATTENTION(q, k, v)
print(output)
print(output.shape)