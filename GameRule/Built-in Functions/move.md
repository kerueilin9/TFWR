# move(direction)

Moves the drone into the specified direction by one tile.
If the drone moves over the edge of the farm it wraps back to the other side of the farm.

**Directions:**

- `East` = right
- `West` = left
- `North` = up
- `South` = down

**Returns:** `True` if the drone has moved, `False` otherwise.

**Execution time:** 200 ticks if the drone has moved, 1 tick otherwise.

## Example

```python
move(North)
```

**See also:** [Expand_1](../Unlocks/Expand%201.md)
