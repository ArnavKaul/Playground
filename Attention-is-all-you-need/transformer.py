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




# d_model is the full size of each token's vector across the model, 
# and d_k is the smaller slice of that vector given to each attention head 
# (specifically for Queries and Keys).



class TokenEmbedding(nn.Module):
    def __init__(self,vocab_size,d_model):
        super().__init__()
        self.vocab_size=vocab_size
        self.d_model=d_model
        self.embedding=nn.Embedding(vocab_size,d_model)
         
    def forward(self,x):
        output=self.embedding(x)
        return output * math.sqrt(self.d_model)

        

class MHA(nn.Module):
    def __init__(self, d_model, num_heads):
        super().__init__()
        self.num_heads=num_heads
        self.W_Q = nn.Linear(d_model, d_model, bias=False)
        self.W_K = nn.Linear(d_model, d_model, bias=False)
        self.W_V = nn.Linear(d_model, d_model, bias=False)
        self.W_O = nn.Linear(d_model, d_model, bias=False)
        self.d_model = d_model
        self.d_k = d_model // num_heads

    #standard MHA splits all three: Q, K and V.  
    def forward(self,X):
        
        q = self.W_Q(X)
        k= self.W_K(X) 
        v = self.W_V(X)
        start=0
        end=self.d_k
        head_outputs=[]
        for i in range(self.num_heads):
            q_head=q[:,start:end]
            k_head=k[:,start:end]
            v_head=v[:,start:end]
            head_output=ATTENTION(q_head,k_head,v_head)
            head_outputs.append(head_output)
            start+=self.d_k
            end+=self.d_k
        concatenated=torch.cat(head_outputs, dim=1)
        return self.W_O(concatenated) 

tokens = torch.tensor([12, 56, 89])

embedding = TokenEmbedding(vocab_size=1000, d_model=8)

X = embedding(tokens)

print(X)
print(X.shape)
   