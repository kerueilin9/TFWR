# set_world_size(size)

Limits the size of the farm to better see what's happening.
Also clears the farm and resets the drone position.
Sets the farm to a size x size grid.
The smallest size possible is 3.
A size smaller than 3 will change the grid back to its full size.
The effect will also stop when the execution stops.

**Returns:** `None`

**Execution time:** 200 ticks

## Example

```python
set_world_size(5)
```

**See also:** [Debug2](../Unlocks/Debug2.md)
