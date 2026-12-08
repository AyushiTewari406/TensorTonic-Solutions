import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    mean=np.mean(x)
    sum=0
    for i in range(0,len(x)):
        a=(x[i]-mean)**2
        sum=sum+a
    var=sum/(len(x)-1)
    sd=var**0.5
    ans={"variance":var,"standard_deviation":sd}
    return ans
    pass