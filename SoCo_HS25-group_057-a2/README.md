# Interpreter
This interpreter allows users, to compute things. By using a Language, which can be understood and used by a normal person. Our basis for the interpreter is the interpreter.py code from session four.
## Basic operations and expressions
### Comparison Operations
### Arithmetic Operations
The interpreter supports arithmetic operations. do_absolutwert, do_addieren and do_subtrahieren were already implemented in session four, so we only had to add multiplication, division, potentiation and modulo.
- do_multiplizieren takes two arguments and returns the product of those two arguments.
- do_dividieren takes two arguments and returns the result of the division.
- do_potenz takes two arguments and returns the result of the potentiation.
- do_modulo takes two arguments and returns the result.
### Boolean Operations
The interpreter supports Boolean logic using operations like and, or, and not to evaluate conditions.
### Loop support
Implemented with a while condition. It is like a normal while loop, but the condition is checked after the body is executed and not before.
## Arrays and Sets in LGL
### Sets
### Arrays
The interpreter supports various interactions with arrays. Like creating, editing, getting the length, getting a value at a certain index and concatenating two arrays.
- do_create_array takes one argument of type int. And returns an array with the given length. All values are set to 0.
- do_get_array takes two arguments. The first one is an existing array and the second one an index, which has to be smaller then the length of the array. It than returns the value of the array at the given index.
- do_set_array takes three arguments. An existing array, an index and a value. It then changes the value of the array at the given index to the new value. At the end the changed array is returned.
- do_size_array takes one argument which is an existing array. It then returns the length of the array.
- do:concatenate takes three arguments. The name of the array to be created and two existing arrays. It then combines the two existing arrays and stores the new array with the given name in the environment.
## Functional Programming Elements
### Map
The map function applies a user-defined function to every element of an input array recursively.Collecting the results into a new array.
### Reduce
The reduce function aggregates an array into a single value by recursively applying the given function and maintaining an accumulator.
### Filter
do_filter takes two arguments an array and a function, which work as an condition. It the returns a new array, which only has the elements, which fulfill the condition.
## Visualized Tracing
A tracing mechanism that collects function call entry and exit events with timestamps. Using a stack(list) data structure, the tracing identifies the nested call depths and durations to print them like shown in paper. 