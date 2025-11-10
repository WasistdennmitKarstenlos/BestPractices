# Interpreter
This interpreter allows users, to compute things. By using a Language, which can be understood and used by a normal person.

## Basic operations and expressions
We use the integers 1 to represent True and 0 to represent False.

### Comparison Operations
The interpreter supports the following comparison operators to allow relational evaluation of two operands:

- < — Less than <br/>
    Returns 1 if the left operand is strictly smaller than the right operand, else returns 0.

- \> — Greater than  <br/>
    Returns 1 if the left operand is strictly larger than the right operand, else returns 0.

- <= — Less than or equal <br/>
    Returns 1 if the left operand is smaller than or equal to the right operand, else returns 0.

- \>= — Greater than or equal <br/>
    Returns 1 if the left operand is larger than or equal to the right operand, else returns 0.

- == — equal <br/>
    Returns 1 if both operands have the same value, else returns 0.

- != — Not equal <br/>
    Returns 1 if the operands have different values, else returns 0.


### Arithmetic Operations
The interpreter supports the following arithmetic operations with which users can make calculations:

- \* — Multiplication <br/>
    Returns the product of two operands.

- / — Division <br/>
    Returns the quotient of dividing the left operand by the right operand.

- ^ — Power <br/>
    Raises the left operand to the power of the right operand.

- % — Modulo  <br/>
    Returns the remainder after division of the left operand by the right operand.

### Boolean Operations
The interpreter supports the following boolean opeartions:

- AND  <br/>
    Returns 1 if both inputs are 1, else returns 0.

- OR  <br/>
    Returns 1 if both inputs, or one of both inputs is 1, else returns 0.

- NOT  <br/>
    Returns inversion of the input value. If input is 1, returns 0. If input is 0, returns 1.

### Loop support
Implemented with a while condition. It is like a normal while loop, but the condition is checked after the body is executed and not before.


## Arrays and Sets in LGL
### Arrays
The interpreter supports the following array operations:

- Create new array of fixed size  <br/>
    Initializes an array of a fixed length with all values set to 0.

- Get value of position i  <br/>
    Retrieves the value at index i of the array.

- Set value of position i  <br/>
    Sets the value at index i of the array.

- Get size of an array  <br/>
    Returns the total number of elements in the array.

- Concatenate two arrays  <br/>
    Appends the contents of the second array to the first. The arrays may differ in length.

### Sets
The interpreter supports the following set operations:

- Create empty set <br/>
    Initializes an empty set with no elements.

- Insert element into set  <br/>
    Inserts a new element, if it doesn ot already exists in the set. Preserver the set condition, such that all elements remain unique.

- Check if element exists in set   <br/>
    Returns 1 if the element exists in the set, else returns 0.

- Get size of a set  <br/>
    Returns the total number of elements in the set. 

- Merge 2 sets  <br/>
    Combines all unique elements from both sets into a new set. There may not be any duplicate elements.  


## Functional Programming Elements
### Map
The map function applies a user-defined function to every element of an input array recursively.Collecting the results into a new array.

### Reduce
The reduce function aggregates an array into a single value by recursively applying the given function and maintaining an accumulator.

### Filter
The filter function selects only the elements from an array that match a specified condition.

## Visualized Tracing
A tracing mechanism that collects function call entry and exit events with timestamps. Using a stack(list) data structure, the tracing identifies the nested call depths and durations to print them as shown in paper. <br/>

We only print the names of user defined functions and commonly used functions.

## Use of Generative AI
### Prompting Strategy
Used AI to get feedback of code parts, understand error feedbacks in python and learning about Gitlab and Gitkraken.

### Prompting (not ordered)
### 1. Prompt
1.do_until ist wie eine while loop oder ausser das nach dem ausführen condition gechekckt wird oder

### 2. Prompt
2.Brauch ich ein lokales environment für map. Macht das sinn?

### 3. Prompt
3.Ok ich hab jetzt bei gitkraken ein problem. Ein kolege hat schon sachen in main reingetan. Soll ich jetzt mergen oder erstmal pullen

### 4. Prompt
4.Muss ich do_print() separat tracen und nicht mit do_call() oder?

### 5. Prompt
5.Wie könnte ich ein tracing einbauen in diesen code? Ich habe bereits bei der call und print funktion tracing eingebaut, damit man messen kann wie lange eine funktionsaufruf von anfang bis schluss braucht. In main muss ich das noch platzieren aber dafür brauche ich eine funktion die alles zusammenfasst und richtig die dauer printet. Soll ich dafür auf stack artige Listen setzen oder lieber durch das Array durchiterieren?

### 6. Prompt
1. does this code fragment work for the first part of the following task? 
def do_create_array(length, envs): 
assert len(length) == 1 
array = [] 
while length > 0: 
array.append(0) length -=1 
return array. 
• Objective: Extend the LGL interpreter by adding support for arrays, sets, and some common array and set operations. • Implementation – Arrays: Implement the following array operations: ∗ Creating a new array of fixed size. Note that all array elements should be initialized to zero. ∗ Getting the value at position i of an array. ∗ Setting the value at position i of an array. ∗ Getting the size of an array. ∗ Concatenate two arrays together. The arrays do not have to be the same length. For example: A = [1, 2, 3, 4] B = [10, 11] CONCATENATE A B = [1, 2, 3, 4, 10, 11]

### 7. Prompt
2. would it work like this? 
def do_create_array(length, envs):
    assert isinstance(length, int)
    assert length >=0
    array = []
    while length > 0:
        array.append(0)
        length -=1
    return array

### 8. Prompt
3. does this work fine for the array implementation in step 2? 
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

### 9. Prompt
4. Wieso funktioniert do_filter so nicht? 
def do_filter(args, envs):
    assert len(args) == 2
    object = do(args[0], envs)
    arr = []
    for element in object:
        if do([args[1], element], envs) == True:
            arr.append(element)
    return arr

