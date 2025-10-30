# get_water()

Get the current water level under the drone.

**Returns:** The water level under the drone as a number between 0 and 1.

**Execution time:** 1 tick

## Example

```python
if get_water() < 0.5:
    use_item(Items.Water)
```

**See also:** [Watering](../Unlocks/Watering.md)
