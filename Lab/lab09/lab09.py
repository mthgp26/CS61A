# repeat
def repeat(f, n):
    """Write the function repeat, 
    which takes in a function f and a number n, 
    and outputs a new function. 
    This new function takes in a number x 
    and returns the result of calling f on x a total of n times"""
    if n == 1:
        return lambda x: f(x)
    else:
        return lambda x: repeat(f, n-1)(f(x))
    
def loop_gcd(m, n):
    """the gcd algorithm implemented by loop"""
    r = m%n
    while r > 0:
        m = n
        n = r
        r = m%n
    return n
        
        
    
def gcd(m, n):
    """the gcd algorithm implemented by recursion"""
    m, n = max(m, n), min(m, n)
    if m%n == 0:
        return n
    else:
        return gcd(n, m%n)
    