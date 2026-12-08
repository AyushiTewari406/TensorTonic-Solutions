from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    c=Counter(x)
    a=np.mean(x)
    b=np.median(x)
    cnt=0
    val=0
    for i,j in c.items():
        if(c[i]>cnt):
            cnt=j
            val=i
    ans={"mean":a,"median":b,"mode":val}
    return ans
    pass