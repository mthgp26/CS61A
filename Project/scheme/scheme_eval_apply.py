import sys

from pair import *
from scheme_utils import *
from ucb import main, trace

import scheme_forms

##############
# Eval/Apply #
##############

def scheme_eval(expr, env, _=None): # Optional third argument is ignored
    """Evaluate Scheme expression EXPR in Frame ENV.

    >>> expr = read_line('(+ 2 2)')
    >>> expr
    Pair('+', Pair(2, Pair(2, nil)))
    >>> scheme_eval(expr, create_global_frame())
    4
    """
    # Evaluate atoms 原子类型求值
    print("DEBUG:", "===calling scheme_eval()===")
    print("DEBUG:", "expr:")
    print("DEBUG:", expr)
    if scheme_symbolp(expr): 
        # 如果已经定义过宏，直接查找当前环境的lookup
        print("DEBUG:", "===symbol===")
        print("DEBUG:", expr)
        return env.lookup(expr)
    elif self_evaluating(expr): 
        print("DEBUG:", "===self_evaluating===")
        print("DEBUG:", expr)
        # 如果是自求值语句（int, boolean, nil）直接返回求值结果
        return expr

    # All non-atomic expressions are lists (combinations) 组合类型求值
    if not scheme_listp(expr): 
        # 对于语法错误的表达式，掷出异常
        raise SchemeError('malformed list: {0}'.format(repl_str(expr)))
    first, rest = expr.first, expr.rest
    if scheme_symbolp(first) and first in scheme_forms.SPECIAL_FORMS:
        return scheme_forms.SPECIAL_FORMS[first](rest, env) 
        # 将expr格式化找到对应的special form进行处理
    else:
        # BEGIN PROBLEM 3
        "*** YOUR CODE HERE ***"
        if not isinstance(expr.first, Pair): 
            operator = env.lookup(expr.first)
            print("DEBUG:", "operator is:")
            print("DEBUG:", operator)
        else:
            print("DEBUG:", "expr.first is a Pair instance")
            operator = scheme_eval(expr.first, env)
            
        if expr.rest is not nil:
            operands = Pair.map(expr.rest, lambda expr: scheme_eval(expr, env))
            return scheme_apply(operator, operands, env)
        else:
            return scheme_apply(operator, nil, env)
        
        # and these argument values.
        # END PROBLEM 3

def scheme_apply(procedure, args, env):
    """Apply Scheme PROCEDURE to argument values ARGS (a Scheme list) in
    Frame ENV, the current environment."""
    # 实现函数/procedure作用
    validate_procedure(procedure)
    if not isinstance(env, Frame):
        # 如果env不是一个Frame实例，则出错
       assert False, "Not a Frame: {}".format(env)
    if isinstance(procedure, BuiltinProcedure):
        # 对于内置函数的处理
        # BEGIN PROBLEM 2
        "*** YOUR CODE HERE ***"
        # Convert the Scheme list to a Python list of arguments.
        py_args = []
        while args is not nil:
            py_args.append(args.first)
            args = args.rest
        print("DEBUG:", py_args)
        # If procedure.need_env is True, 
        # then add the current environment env as the last argument to this Python list
        if procedure.need_env:
            py_args.append(env)
        # END PROBLEM 2
        try:
            # BEGIN PROBLEM 2
            "*** YOUR CODE HERE ***"
            return procedure.py_func(*py_args)
            # END PROBLEM 2
        except TypeError as err:
            raise SchemeError('incorrect number of arguments: {0}'.format(procedure))
    elif isinstance(procedure, LambdaProcedure):
        # 处理lambda语句
        # BEGIN PROBLEM 9
        "*** YOUR CODE HERE ***"
        new_env = procedure.env.make_child_frame(procedure.formals, args)
        return eval_all(procedure.body, new_env)
        
        # END PROBLEM 9
    elif isinstance(procedure, MuProcedure):
        # 处理mu语句
        # BEGIN PROBLEM 11
        "*** YOUR CODE HERE ***"
        # END PROBLEM 11
    else:
        assert False, "Unexpected procedure: {}".format(procedure)

def eval_all(expressions, env):
    """Evaluate each expression in the Scheme list EXPRESSIONS in
    Frame ENV (the current environment) and return the value of the last.

    >>> eval_all(read_line("(1)"), create_global_frame())
    1
    >>> eval_all(read_line("(1 2)"), create_global_frame())
    2
    >>> x = eval_all(read_line("((print 1) 2)"), create_global_frame())
    1
    >>> x
    2
    >>> eval_all(read_line("((define x 2) x)"), create_global_frame())
    2
    """
    # BEGIN PROBLEM 6
    # return scheme_eval(expressions.first, env) # replace this with lines of your own code
    if expressions is nil:
        return None
    elif expressions.rest is nil:
        return scheme_eval(expressions.first, env)
    else:
        scheme_eval(expressions.first, env)
        return eval_all(expressions.rest, env)
    # END PROBLEM 6


################################
# Extra Credit: Tail Recursion #
################################

class Unevaluated:
    """An expression and an environment in which it is to be evaluated."""

    def __init__(self, expr, env):
        """Expression EXPR to be evaluated in Frame ENV."""
        self.expr = expr
        self.env = env

def complete_apply(procedure, args, env):
    """Apply procedure to args in env; ensure the result is not an Unevaluated."""
    validate_procedure(procedure)
    val = scheme_apply(procedure, args, env)
    if isinstance(val, Unevaluated):
        return scheme_eval(val.expr, val.env)
    else:
        return val

def optimize_tail_calls(unoptimized_scheme_eval):
    """Return a properly tail recursive version of an eval function."""
    def optimized_eval(expr, env, tail=False):
        """Evaluate Scheme expression EXPR in Frame ENV. If TAIL,
        return an Unevaluated containing an expression for further evaluation.
        """
        if tail and not scheme_symbolp(expr) and not self_evaluating(expr):
            return Unevaluated(expr, env)

        result = Unevaluated(expr, env)
        # BEGIN OPTIONAL PROBLEM 1
        "*** YOUR CODE HERE ***"
        # END OPTIONAL PROBLEM 1
    return optimized_eval














################################################################
# Uncomment the following line to apply tail call optimization #
################################################################

# scheme_eval = optimize_tail_calls(scheme_eval)
