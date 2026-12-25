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
    sum_=0
    for i in range(len(v)):
        sum_+=math.exp(v[i])
    softmax_v=[]
    for i in range(len(v)):
        softmax_v.append(math.exp(v[i])/sum_)

    return  torch.stack(softmax_v)
   #GREATER VA;UES ARE AS CLOSE TO 1 AAND SMALLER TO 0

def ATTENTION(q,k,v):
   k_t=compute_transpose(k)
   soft_max_v=compute_softmax(compute_dot(q,k_t)/math.sqrt(k.shape[-1]))
   attention=soft_max_v*v
   return attention

