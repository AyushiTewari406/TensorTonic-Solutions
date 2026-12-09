import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    coeff=math.comb(n,k)
    pmf=coeff*(p**k)*(1-p)**(n-k)
    cdf=0
    for i in range(0,k+1):
        c=math.comb(n,i)
        cdf+=c*(p**i)*(1-p)**(n-i)
    ans={"pmf":pmf,"cdf":cdf}
    return ans
    
    pass