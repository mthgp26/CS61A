def square(x): return x * x


def pow(base, exp):
    if exp == 0:
        return 1
    elif exp == 1:
        return base
    elif exp == 2:
        return square(base)
    elif exp // 2 == 0:
        return pow(square(base), exp/2)
    else:
        return base * pow(square(base), (exp-1)/2)


def repeatedly_cube(n, x):
    if n == 0:
        return x
    else:
        y = repeatedly_cube(n-1, x)
        return y*y*y
