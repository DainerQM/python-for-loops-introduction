# Introduction to the for Loop in Python

A `for` loop repeats a block of code once for each item in a sequence. Use it when you know how many times to repeat, or when you want to visit every character of a string.

The `for_loops_examples.py` file demonstrates the ideas in this guide using simple loops, `if` statements, and `print()` statements. It does not define any functions or use advanced Python features. The only iterable used besides `range()` is the string.

Run the examples with:

```
python for_loops_examples.py
```

## Basic Structure

```python
for variable in sequence:
    # code that runs once per item
```

- `variable` is a name you choose. On each turn it holds the current item.
- `sequence` is what the loop walks through, such as `range(5)` or a string.
- The indented lines are the body of the loop.
- Do not forget the colon `:` at the end of the first line.

## 1. Looping with range()

`range()` produces a sequence of numbers. It has three forms:

| Form                          | Meaning                              | Result                |
| ----------------------------- | ------------------------------------ | --------------------- |
| `range(stop)`                 | from 0 up to, but not including, stop | `range(5)` → 0 1 2 3 4 |
| `range(start, stop)`          | from start up to, but not including, stop | `range(1, 6)` → 1 2 3 4 5 |
| `range(start, stop, step)`    | same, changing by step each turn     | `range(0, 11, 2)` → 0 2 4 6 8 10 |

The stop value is never included. This is the most common source of mistakes: `range(5)` gives five numbers, but the last one is 4.

A negative step counts backwards:

```python
for number in range(5, 0, -1):
    print(number)
```

Output: `5 4 3 2 1`, each on its own line.

## 2. Repeating an Action

If you only need to repeat something, the loop variable can be ignored:

```python
for repetition in range(3):
    print("Hello!")
```

## 3. Accumulators

A variable created before the loop can keep a running result:

```python
total = 0
for number in range(1, 6):
    total = total + number
print(total)
```

Output: `15`

## 4. Looping Over a String

A string is a sequence of characters, so a `for` loop can visit each one:

```python
word = "Python"
for letter in word:
    print(letter)
```

Output: `P y t h o n`, each on its own line.

Combined with an `if` statement, the loop can count or filter characters. The example file counts the vowels in a phrase and reverses a word by building a new string one character at a time.

## 5. for vs while

| Use `for` when...                              | Use `while` when...                         |
| ---------------------------------------------- | ------------------------------------------- |
| You know how many times to repeat              | You do not know how many times to repeat    |
| You want to visit every character of a string  | You repeat until a condition becomes False  |

A `for` loop manages the counter by itself, so there is no risk of forgetting to update it and creating an infinite loop.

## Common Mistakes

- Forgetting that `range(5)` stops at 4.
- Forgetting the colon `:` after the `for` line.
- Forgetting to indent the body of the loop.
- Using `range(5, 0)` to count down. Without a negative step it produces nothing; use `range(5, 0, -1)`.

## Practice

1. Print the numbers from 1 to 10.
2. Print only the odd numbers from 1 to 15.
3. Print a countdown from 10 to 1 and then `Go!`.
4. Calculate the sum of the numbers from 1 to 100.
5. Print the multiplication table of any number from 1 to 10.
6. Print each letter of your name on its own line.
7. Count how many times the letter `a` appears in a sentence.
8. Reverse a word of your choice.
