# wait_for(drone)

Waits until the given drone terminates.

**Returns:** The return value of the function that the drone was running.

**Execution time:** 1 tick if the awaited drone is already done.

## Example

```python
def get_entity_type_in_direction(dir):
    move(dir)
    return get_entity_type()

def zero_arg_wrapper():
    return get_entity_type_in_direction(North)

handle = spawn_drone(zero_arg_wrapper)
print(wait_for(handle))
```

**See also:** [Mega Farm](../Unlocks/Mega%20Farm.md)
