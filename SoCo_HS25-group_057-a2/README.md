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