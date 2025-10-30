# spawn_drone(function)

Spawns a new drone in the same position as the drone that ran the `spawn_drone(function)` command. The new drone then begins executing the specified function. After it is done, it will disappear automatically.

**Returns:** The handle of the new drone or `None` if all drones are already spawned.

**Execution time:** 200 ticks if a drone was spawned, 1 tick otherwise.

## Example

```python
def harvest_column():
    for _ in range(get_world_size()):
        harvest()
        move(North)

while True:
    if spawn_drone(harvest_column):
        move(East)
```

**See also:** [Mega Farm](../Unlocks/Mega%20Farm.md)
