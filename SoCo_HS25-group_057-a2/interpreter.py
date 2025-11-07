#The base of the file should be obtained from lecture code

import sys
import json
import pprint
import time

env = dict()


def do_set(args, envs):
    assert len(args) == 2
    assert isinstance(args[0], str)
    var_name = args[0]
    var_value = do(args[1], envs)
    env_set(var_name, var_value, envs)
    return var_value


def env_set(name, value, envs):
    assert isinstance(name, str)
    envs[-1][name] = value


def do_get(args, envs):
    assert len(args) == 1
    assert isinstance(args[0], str)
    var_name = args[0]
    return env_get(var_name, envs)
    # assert args[0] in env, f"Unknown variable {args[0]}"
    # return env[args[0]]


def env_get(name, envs):
    assert isinstance(name, str)
    # envs = [{"same":["func",...]},{"num":3}]
    # we do dynamic scoping
    for env in reversed(envs):
        if name in env:
            return env[name]
    assert False, f"Unknown variable {name}"


def do_seq(args, env):
    # ["addieren", 2, 3], ["addieren", 4, 5]
    for each_ops in args:
        res = do(each_ops, env)
    return res


def do_addieren(args, env):
    assert len(args) == 2
    left = do(args[0], env)
    right = do(args[1], env)
    return left + right


def do_absolutewert(args, env):
    assert len(args) == 1
    value = do(args[0], env)
    if value >= 0:
        return value
    return -value


def do_subtrahieren(args, envs):
    assert len(args) == 2
    left = do(args[0], envs)
    right = do(args[1], envs)
    return left - right


def do_lessThan(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return True if left < right else False

def do_greaterThan(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs)
    right = do(args[1],envs)
    return True if left > right else False

def do_lessThanEqual(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return True if left <= right else False

def do_greaterThanEqual(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return True if left >= right else False

def do_equal(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return True if left == right else False

def do_notEqual(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return True if left != right else False


def do_multiplizieren(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return left * right 
 

def do_dividieren(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return left / right
 

def do_potenz(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return left ** right 
 

def do_modulo(args, envs): 
    assert len(args) == 2 
    left = do(args[0],envs) 
    right = do(args[1],envs) 
    return left % right 


def do_AND(args, env):
    assert len(args) == 2
    left = do(args[0], env)
    if left == 0:
        return 0
    right = do(args[1], env)
    if right == 0:
        return 0
    return 1


def do_OR(args, env):
    assert len(args) == 2
    left = do(args[0], env)
    if left == 1:
        return 1
    right = do(args[1], env)
    if right == 1:
        return 1
    return 0


def do_NOT(args, env):
    assert len(args) == 1
    value = do(args[0], env)
    if value == 1:
        return 0
    return 1


# do_until() is like a normal while loop, but the condition is checked after the body is executed and not before
def do_until(args, envs):
    assert len(args) == 2   #conditon and body
    condition = args[0]     #bolean expression
    body = args[1]          #list of operations

    # execute body until condition is True
    while True:
        do(body, envs)

        # check condition output after body execution, if true break
        result = do(condition, envs)
        if result == 1:
            break

    return None


# Set 
def do_set_create(args, env):
    assert len(args) == 0
    return set()

def do_set_insert(args, env):
    mySet = do(args[0], env)
    assert len(args) >= 2 and isinstance(mySet, set)
    for a in args[1:]:
        value = do(a, env)
        mySet.add(value)
    return mySet

def do_set_exists(args, env):
    assert len(args) == 2
    mySet = do(args[0], env)
    value = do(args[1], env)
    return True if value in mySet else False

def do_set_merge(args, env):
    assert len(args) == 2
    set1 = do(args[0], env)
    set2 = do(args[1], env)
    
    for e in set2:
        set1.add(e)
    return set1


def do_set_size(args, env):
    assert len(args) == 1
    mySet = do(args[0], env)
    return len(mySet)


def do_create_array(args, envs):
    assert len(args) == 1
    length = do(args[0],envs)
    assert isinstance(length, int)
    assert length >=0
    array = []
    while length > 0:
        array.append(0)
        length -=1
    return array


def do_get_array(args, envs):
    assert len(args) == 2
    array = do(args[0], envs)
    index = do(args[1], envs)
    assert isinstance(array, list)
    assert isinstance(index, int)
    assert index < len(array)
    return array[index]


def do_set_array(args, envs):
    assert len(args) == 3
    array = do(args[0], envs)
    index = do(args[1], envs)
    val = do(args[2], envs)
    assert isinstance(array, list)
    assert isinstance(index, int)
    assert index < len(array)
    array[index] = val
    return array


def do_size_array(args, envs):
    assert len(args) == 1
    array = do(args[0], envs)
    return len(array)


def do_concatenate(args, envs):
    assert len(args) == 3
    name = args[0]
    assert isinstance(name, str)
    arr1 = do(args[1], envs)
    arr2 = do(args[2], envs)
    array = arr1 + arr2
    env_set(name, array, envs)
    return array


def do_map(args, envs):
    # map needs array and function name
    if len(args) != 2:
        raise ValueError("Map has 2 arguments")

    list_original = do(args[0], envs)

    function_name = args[1]
    function_dev = env_get(function_name, envs)

    parameter = function_dev[1]
    body = function_dev[2]

    res = []
    for element in list_original:
        # Local env for each element in the array, so that it can be appended to envs and removed after use
        local_env = {parameter[0]: element}
        envs.append(local_env)
        mapped_value = do(body, envs)
        res.append(mapped_value)
        envs.pop()
    return res


def do_reduce(args, envs):
    # reduce needs array and function name
    if len(args) != 2:
        raise ValueError("Reduce has 2 arguments")

    list_original = do(args[0], envs)
    function_name = args[1]

    # Base Case
    if len(list_original) == 1:
        return list_original[0]

    function_dev = env_get(function_name, envs)
    parameter = function_dev[1]
    body = function_dev[2]

    first = list_original[0]
    second = list_original[1]
    rest = list_original[2:]

    local_env = {parameter[0]: first, parameter[1]: second}
    envs.append(local_env)
    # function call: addieren(first, second)
    result = do(body, envs)
    envs.pop()

    # recursive call to reduce with new array
    new_array = [result] + rest
    return do_reduce([new_array, function_name], envs)


def do_filter(args, envs):
    assert len(args) == 2
    object = do(args[0], envs)
    arr = []
    for element in object:
        if do(["call", args[1], element], envs) == True:
            arr.append(element)
    return arr


def do_print(args, env):
    trace_input("print")
    args = [do(a, env) for a in args]
    print(*args)
    trace_func_exit("print")
    return None


def do_func(args, env):
    assert len(args) == 2
    params = args[0]
    body = args[1]
    return ["func", params, body]


# ["call",
#   "same", 3]
def do_call(args, envs):
    assert len(args) >= 1
    assert isinstance(args[0], str)
    # Tracing
    trace_input(args[0])

    name_func = args[0]  # same
    values = [do(a, envs) for a in args[1:]]  # [3]

    func = env_get(name_func, envs)  # ["func",["num"],["get","num"]]
    assert isinstance(func, list) and (func[0] == "func")
    params = func[1]
    body = func[2]
    assert len(values) == len(params), f"You passed {len(values)} parameters instead of {len(params)}"

    local_env = dict()
    # params = ["num","num2"]
    # values = [3,4]
    # {"num":3, "num2":4}
    for index, param_name in enumerate(params):
        local_env[param_name] = values[index]
    envs.append(local_env)
    result = do(body, envs)  # ["get","num"]
    envs.pop()

    # Tracing
    trace_func_exit(args[0])

    return result


# {"addieren":do_addieren,
#  "absolutewert":do_absolutewert,
#  "set":do_set,
#  ...}
OPS = {
    name.replace("do_", ""): func
    for (name, func) in globals().items()
    if name.startswith("do_")
}


# OPS_EASY = {}
# for (name,func) in globals().items():
#     if name.startswith("do_"): #do_addieren
#         operation_name = name.replace("do_","") # addieren
#         OPS_EASY[operation_name] = func # "addieren" : do_addieren


def do(program, envs):  # ["addieren",1,2]
    if isinstance(program, int):
        return program
    if isinstance(program, list):
        # If empty list or first element is not a string, treat as real array, not as an operation
        if len(program) == 0 or not isinstance(program[0], str):
            return program

        # otherwise, it's an operation
        assert program[0] in OPS, f"Unkown operation {program[0]}"
        func = OPS[program[0]]
        return func(program[1:], envs)

    return program


# Step 4 : Trace feature
# 1. Added Trace_on variable to check if tracing is enabled
# 2. Added Trace_inputs list to store tracing information
# 3. Created trace_input and trace_func_exit functions to log tracing information
# 4. Adjusted do_call to call trace_input and trace_func_exit
# 5. Adjusted do_print() to call trace_input and trace_func_exit
# 6. print_trace() function to print the trace in a structured format.
# 7. main() adjusting to call tracing function if --trace is provided in command line arguments.

Trace_on = "--trace" in sys.argv
Trace_inputs = []
def trace_input(name):
    if Trace_on:
        Trace_inputs.append((name, "enter", time.perf_counter()))

def trace_func_exit(name):
    if Trace_on:
        Trace_inputs.append((name, "exit", time.perf_counter()))


def print_trace():
    if not Trace_on:
        return

    print("\nmain")

    durations = {}
    # stack to keep track of depth of function calls
    stack = []

    # first pass to calculate durations
    for name, event, timestamp in Trace_inputs:
        if event == "enter":
            stack.append((name, timestamp))

        elif event == "exit":
            if len(stack) != 0:
                func_name, start_time = stack.pop()
                duration = (timestamp - start_time) * 1000
                durations[(func_name, start_time)] = duration

    # second pass to print trace with durations
    stack = []
    for name, event, timestamp in Trace_inputs:
        if event == "enter":
            depth = len(stack)

            if depth == 0:
                beginning = "+-- "
            else:
                beginning = "|   " * depth + "+-- "

            # Get duration
            duration = durations.get((name, timestamp),0)

            print(f"{beginning}{name} ({duration:.2f}ms)")
            stack.append(name)

        elif event == "exit":
            if len(stack) != 0:
                stack.pop()


def main():

    if sys.argv[1] == "--trace":
        filename = sys.argv[2]
    else:
        filename = sys.argv[1]

    with open(filename, 'r') as f:
        program = json.load(f)
        envs = [dict()]
        result = do(program, envs)

    print_trace()

    print(">>>", result)
    pprint.pprint(envs)


if __name__ == '__main__':
    main()