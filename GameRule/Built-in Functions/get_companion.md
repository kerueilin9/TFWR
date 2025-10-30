# get_companion()

Get the preferred companion of the plant under the drone.

**Returns:** A tuple of the form `(companion_type, (companion_x_position, companion_y_position))`

**Execution time:** 1 tick

## Example

```python
companion = get_companion()
if companion != None:
    plant_type, (x, y) = companion
    print("Companion:", plant_type, "at", x, ",", y)
```

**See also:** [Polyculture](../Unlocks/Polyculture.md)
