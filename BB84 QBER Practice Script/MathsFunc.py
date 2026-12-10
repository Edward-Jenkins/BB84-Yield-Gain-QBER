#Calculate Binary Entropy 

import numpy as np

def binary_entropy(q):
    return -q*np.log2(q)-(1-q)*np.log2(1-q)


# def binary_entropy(q : np.ndarray):
#     '''
#     Calculate the Binary Shannon entropy H(q).

#     | Args:
#     |   q : np.ndarray, Quantum Bit Error Rate (QBER), 0 <= q <= 1.   
    
#     | Returns: 
#     |   H : np.ndarray, Binary entropy values.
#     '''

#     # Ensures q is treated as an array
#     q = np.asarray(q)

#     # Create an array of zeros with same shape as input array q
#     # This sets H=0 for edge cases where q=0 or q=1
#     H = np.zeros_like(q, dtype=float)

#     # Create boolean mask for elements where formula is numerically stable
#     valid_mask = (q > 0) & (q < 1)
#     q_valid = q[valid_mask]

#     # Calculate Shannon Entropy only for the elements identified by the mask
#     # Avoids the log2(0) calculation error. 
#     H[valid_mask] = -q_valid * np.log2(q_valid) - (1 - q_valid) * np.log2(1 - q_valid)

#     # Return a float if a float was passed in, otherwise return the array
#     if H.ndim ==0:
#         return H.item()
#     return H 

#     # q = np.clip(q, 1e-12, 1-1e-12) # avoid log2(0)
#     # H : np.ndarray = -q * np.log2(q) - (1 - q) * np.log2(1 - q)
#     # return H 
