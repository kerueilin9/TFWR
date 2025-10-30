# random()

Samples a random number between 0 (inclusive) and 1 (exclusive).

**Returns:** The random number.

**Execution time:** 1 tick

## Example

```python
def random_elem(list):
    index = random() * len(list) // 1
    return list[index]
```
