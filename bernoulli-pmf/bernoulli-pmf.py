import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    ans=[]
    for i in range(0,len(x)):
        if(x[i]==0):
            ans.append(1-p)
        else:
            ans.append(p)
    mean=p
    var=p*(1-p)
    ansdict={"pmf":ans,"mean":mean,"variance":var}
    return ansdict
        
    pass