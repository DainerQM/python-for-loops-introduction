# for_loops_examples.py
# Examples of the for loop: range() and iterating over strings.
# Run it with: python for_loops_examples.py

# 1. range() with one argument: range(stop)
# Counts from 0 up to, but NOT including, the stop value.
print("1. range(5)")
for number in range(5):
    print(number)

# 2. range() with two arguments: range(start, stop)
# Counts from start up to, but NOT including, stop.
print()
print("2. range(1, 6)")
for number in range(1, 6):
    print(number)

# 3. range() with three arguments: range(start, stop, step)
# The step is how much the number changes on each turn.
print()
print("3. range(0, 11, 2)  -> even numbers")
for number in range(0, 11, 2):
    print(number)

# 4. A negative step counts backwards.
print()
print("4. range(5, 0, -1)  -> countdown")
for number in range(5, 0, -1):
    print(number)
print("Liftoff!")

# 5. Repeating an action a fixed number of times.
# The loop variable is not used inside the loop; it only counts the turns.
print()
print("5. Repeating an action 3 times")
for repetition in range(3):
    print("Hello!")

# 6. Accumulator: adding up numbers.
# total remembers the result from one turn to the next.
print()
print("6. Sum of the numbers from 1 to 5")
total = 0
for number in range(1, 6):
    total = total + number
    print("Added", number, "-> total is now", total)
print("Final total:", total)

# 7. A multiplication table.
print()
print("7. Multiplication table of 3")
for number in range(1, 6):
    print("3 x", number, "=", 3 * number)

# 8. Iterating over a string: one character per turn.
# A string is made of characters, so a for loop can visit each one.
print()
print("8. Iterating over the string 'Python'")
word = "Python"
for letter in word:
    print(letter)

# 9. Counting with a condition inside the loop.
print()
print("9. Counting vowels in a phrase")
phrase = "programming is fun"
vowels = 0
for character in phrase:
    if character == "a" or character == "e" or character == "i" or character == "o" or character == "u":
        vowels = vowels + 1
print("The phrase has", vowels, "vowels")

# 10. Building a new string, one character at a time.
# Putting each new letter BEFORE the others reverses the word.
print()
print("10. Reversing a word")
reversed_word = ""
for letter in word:
    reversed_word = letter + reversed_word
print("Original:", word)
print("Reversed:", reversed_word)

# 11. for vs while: the same countdown written both ways.
print()
print("11. The same countdown with while and with for")
counter = 3
while counter > 0:
    print("while:", counter)
    counter = counter - 1

for number in range(3, 0, -1):
    print("for:", number)
