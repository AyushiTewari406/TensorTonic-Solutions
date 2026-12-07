import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    x=np.asarray(a,dtype=float)
    y=np.asarray(b,dtype=float)
    if(np.linalg.norm(x)==0 or np.linalg.norm(y)==0) :
           return 0.0
    else:
           return np.dot(x,y)/(np.linalg.norm(x)*np.linalg.norm(y))
    pass