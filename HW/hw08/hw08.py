def asendings(s):
    if s == [] or s[1:] == []:
        return True
    elif s[0] <= s[1]:
        return asendings(s[1:])
    else:
        return False


def my_filter(s, pred):
    if s == []:
        return []
    elif s[1:] == []:
        if pred(s[0]):
            return s
        else:
            return []
    else:
        if pred(s[0]):
            return [s[0]] + my_filter(s[1:], pred)
        else:
            return my_filter(s[1:], pred)


def no_repeat(s):
    if s == []:
        return s
    elif s[1:] == []:
        return s
    else:
        return [s[0]] + no_repeat(my_filter(s[1:], lambda x: False if x == s[0] else True))
