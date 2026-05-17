# hello-utils

A small collection of Python string utility functions.

## Functions

- `reverse_string(s)` — returns the reversed version of a string
- `is_palindrome(s)` — returns `True` if the string reads the same forwards and backwards
- `word_count(s)` — returns the number of wrods in a string

## Usage

```python
from utils import reverse_string, is_palindrome, word_count

reverse_string("hello")   # "olleh"
is_palindrome("racecar")  # True
word_count("hello world") # 2
```
