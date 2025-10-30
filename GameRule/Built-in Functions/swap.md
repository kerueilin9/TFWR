# swap(direction)

Swaps the entity under the drone with the entity next to the drone in the specified direction.
Doesn't work on all entities.
Also works if one (or both) of the entities are `None`.

**Returns:** `True` if it succeeded, `False` otherwise.

**Execution time:** 200 ticks on success, 1 tick otherwise.

## Example

```python
swap(North)
```

**See also:** [Cactus](../Unlocks/Cactus.md)
