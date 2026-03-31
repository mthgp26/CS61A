# You do not need to understand any of this code!
import base64
ob = "CmRlZiBhZGRpdGlvbihleHByKToKICAgIGRpdmlkZW5kID0gZXhwci5maXJzdAogICAgZXhwciA9IGV4cHIucmVzdAogICAgd2hpbGUgZXhwciAhPSBuaWw6CiAgICAgICAgZGl2aXNvciA9IGV4cHIuZmlyc3QKICAgICAgICBkaXZpZGVuZCArPSBkaXZpc29yCiAgICAgICAgZXhwciA9IGV4cHIucmVzdAogICAgcmV0dXJuIGRpdmlkZW5kCgpkZWYgc3VidHJhY3Rpb24oZXhwcik6CiAgICBkaXZpZGVuZCA9IGV4cHIuZmlyc3QKICAgIGV4cHIgPSBleHByLnJlc3QKICAgIHdoaWxlIGV4cHIgIT0gbmlsOgogICAgICAgIGRpdmlzb3IgPSBleHByLmZpcnN0CiAgICAgICAgZGl2aWRlbmQgLT0gZGl2aXNvcgogICAgICAgIGV4cHIgPSBleHByLnJlc3QKICAgIHJldHVybiBkaXZpZGVuZAoKZGVmIG11bHRpcGxpY2F0aW9uKGV4cHIpOgogICAgZGl2aWRlbmQgPSBleHByLmZpcnN0CiAgICBleHByID0gZXhwci5yZXN0CiAgICB3aGlsZSBleHByICE9IG5pbDoKICAgICAgICBkaXZpc29yID0gZXhwci5maXJzdAogICAgICAgIGRpdmlkZW5kICo9IGRpdmlzb3IKICAgICAgICBleHByID0gZXhwci5yZXN0CiAgICByZXR1cm4gZGl2aWRlbmQKCmRlZiBkaXZpc2lvbihleHByKToKICAgIGRpdmlkZW5kID0gZXhwci5maXJzdAogICAgZXhwciA9IGV4cHIucmVzdAogICAgd2hpbGUgZXhwciAhPSBuaWw6CiAgICAgICAgZGl2aXNvciA9IGV4cHIuZmlyc3QKICAgICAgICBkaXZpZGVuZCAvPSBkaXZpc29yCiAgICAgICAgZXhwciA9IGV4cHIucmVzdAogICAgcmV0dXJuIGRpdmlkZW5kCg=="
exec(base64.b64decode(ob.encode("ascii")).decode("ascii"))
##############


def calc_eval(exp):
    """
    >>> calc_eval(Pair("define", Pair("a", Pair(1, nil))))
    'a'
    >>> calc_eval("a")
    1
    >>> calc_eval(Pair("+", Pair(1, Pair(2, nil))))
    3
    """
    if isinstance(exp, Pair):
        # UPDATE THIS FOR Q2, e.g (+ 1 2), + is the operator
        operator = exp.first
        # UPDATE THIS FOR Q2, e.g (+ 1 2), 1 and 2 are operands
        operands = exp.rest
        if operator == 'and':  # and expressions
            return eval_and(operands)
        elif operator == 'define':  # define expressions
            return eval_define(operands)
        else:  # Call expressions
            # UPDATE THIS FOR Q2, what is type(operator)?
            # return calc_apply(OPERATORS[operator] if operator in OPERATORS else bindings[operator], operands)
            # 此处的代码有个越权行为，导致出现了这样奇怪的补丁写法，下面修正：
            return calc_apply(calc_eval(operator), operands.map(calc_eval))
            # 这里秩序递归地处理operator即可跳出此if分支执行下面的几个分支
            # 最开始我百思不得其解这个条件优先级这么高我该怎么处理operator的问题，
            # 经过Copilot指点才发现只要简单地递归处理即可
            # 另外把operands直接递归地丢给calc_eval是个不负责的行为，
            # 这会导致写floor_div等函数时打破抽象屏障
            # 另外的问题是interpreter的设计理念是，函数调用前，
            # 表达式必须先求值，因此传入的operand必须是个纯数字链表
            # 如何理解operands.map(calc_eval)？
            # 比如说链表中有嵌套的结构：( (+ 1 1) 2)
            # 通过map(calc_eval)就可以把它降维打击成 (2 2)
    elif exp in OPERATORS:   # Looking up procedures
        return OPERATORS[exp]
    elif isinstance(exp, int) or isinstance(exp, bool):   # Numbers and booleans
        return exp
    elif exp in bindings:  # CHANGE THIS CONDITION FOR Q4 where are variables stored?
        # UPDATE THIS FOR Q4, how do you access a variable?
        return bindings[exp]


def calc_apply(op, args):
    return op(args)


def floor_div(args):
    """
    >>> floor_div(Pair(100, Pair(10, nil)))
    10
    >>> floor_div(Pair(5, Pair(3, nil)))
    1
    >>> floor_div(Pair(1, Pair(1, nil)))
    1
    >>> floor_div(Pair(5, Pair(2, nil)))
    2
    >>> floor_div(Pair(23, Pair(2, Pair(5, nil))))
    2
    >>> calc_eval(Pair("//", Pair(4, Pair(2, nil))))
    2
    >>> calc_eval(Pair("//", Pair(100, Pair(2, Pair(2, Pair(2, Pair(2, Pair(2, nil))))))))
    3
    >>> calc_eval(Pair("//", Pair(100, Pair(Pair("+", Pair(2, Pair(3, nil))), nil))))
    20
    """
    "*** YOUR CODE HERE ***"
    # 由上述越权行为导致的连锁反应
    # dividend = calc_eval(args.first)
    # divisor = calc_eval(args.rest.first)
    # 我们不再需要再此处调用calc_eval了，因为把表达式求干净本来就不是floor_div的活
    # 怪不得当时我写的时候纳闷为什么给的测试样例都是纯数值，为此还多虑了半天
    # 现在看来确实是一只公鸡要下蛋，不是它的活它要干
    dividend = args.first
    divisor = args.rest.first

    if len(args) == 2:
        return dividend // divisor
    else:
        new_args = Pair(dividend//divisor, args.rest.rest)
        return floor_div(new_args)


scheme_t = True   # Scheme's #t
scheme_f = False  # Scheme's #f


def eval_and(expressions):
    """
    >>> calc_eval(Pair("and", Pair(1, nil)))
    1
    >>> calc_eval(Pair("and", Pair(False, Pair("1", nil))))
    False
    >>> calc_eval(Pair("and", Pair(1, Pair(Pair("//", Pair(5, Pair(2, nil))), nil))))
    2
    >>> calc_eval(Pair("and", Pair(Pair('+', Pair(1, Pair(1, nil))), Pair(3, nil))))
    3
    >>> calc_eval(Pair("and", Pair(Pair('-', Pair(1, Pair(0, nil))), Pair(Pair('/', Pair(5, Pair(2, nil))), nil))))
    2.5
    >>> calc_eval(Pair("and", Pair(0, Pair(1, nil))))
    1
    >>> calc_eval(Pair("and", nil))
    True
    """
    "*** YOUR CODE HERE ***"
    if len(expressions) == 0:
        print("DEBUG:", "nil")
        return scheme_t

    if len(expressions) == 1:
        # if expressions.rest is nil: 会更好
        return calc_eval(expressions.first)

    result = calc_eval(expressions.first)
    if result is scheme_f:
        # 不能反过来写，因为scheme_f的原像是False的原像的超集，
        # 另外is可以用来判断scheme_f，==不行
        print("DEBUG:", "result:")
        print("DEBUG:", result)
        print("DEBUG:", "result is scheme_f")
        return result
    else:
        print("DEBUG:", "result:")
        print("DEBUG:", result)
        print("DEBUG:", "result is scheme_t")
        return eval_and(expressions.rest)


bindings = {}


def eval_define(expressions):
    """
    >>> eval_define(Pair("a", Pair(1, nil)))
    'a'
    >>> eval_define(Pair("b", Pair(3, nil)))
    'b'
    >>> eval_define(Pair("c", Pair("a", nil)))
    'c'
    >>> calc_eval("c")
    1
    >>> calc_eval(Pair("define", Pair("d", Pair("//", nil))))
    'd'
    >>> calc_eval(Pair("d", Pair(4, Pair(2, nil))))
    2
    """
    "*** YOUR CODE HERE ***"
    symbol = expressions.first
    # if len(expressions.rest) == 1:
    #     expression = calc_eval(expressions.rest.first)
    # copilot说我这里完全是多虑了，并且还会导致一个问题是：
    # 如果使用了(define a)这种错误写法的话，这个if循环没有命中，
    # 抛出的错误会是"UnboundLocalError"，因为expression没有初始化，
    # 这个错误并不是一个明确的错误，
    # 删掉这句话之后如果再遇到这种写法会抛出"AttributeError"（因为expression缺少了成分）
    # 这是个明确的错误
    bindings[symbol] = calc_eval(expressions.rest.first)

    return symbol


OPERATORS = {"//": floor_div, "+": addition,
             "-": subtraction, "*": multiplication, "/": division}


class Pair:
    """A pair has two instance attributes: first and rest. rest must be a Pair or nil

    >>> s = Pair(1, Pair(2, nil))
    >>> s
    Pair(1, Pair(2, nil))
    >>> print(s)
    (1 2)
    >>> print(s.map(lambda x: x+4))
    (5 6)
    """

    def __init__(self, first, rest):
        self.first = first
        self.rest = rest

    def __repr__(self):
        return 'Pair({0}, {1})'.format(repr(self.first), repr(self.rest))

    def __str__(self):
        s = '(' + str(self.first)
        rest = self.rest
        while isinstance(rest, Pair):
            s += ' ' + str(rest.first)
            rest = rest.rest
        if rest is not nil:
            s += ' . ' + str(rest)
        return s + ')'

    def __len__(self):
        n, rest = 1, self.rest
        while isinstance(rest, Pair):
            n += 1
            rest = rest.rest
        if rest is not nil:
            raise TypeError('length attempted on improper list')
        return n

    def __eq__(self, p):
        if not isinstance(p, Pair):
            return False
        return self.first == p.first and self.rest == p.rest

    def map(self, fn):
        """Return a Scheme list after mapping Python function FN to SELF."""
        mapped = fn(self.first)
        if self.rest is nil or isinstance(self.rest, Pair):
            return Pair(mapped, self.rest.map(fn))
        else:
            raise TypeError('ill-formed list')


class nil:
    """The empty list"""

    def __repr__(self):
        return 'nil'

    def __str__(self):
        return '()'

    def __len__(self):
        return 0

    def map(self, fn):
        return self


nil = nil()  # Assignment hides the nil class; there is only one instance
