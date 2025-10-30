# get_entity_type()

Find out what kind of entity is under the drone.

**Returns:** `None` if the tile is empty, otherwise returns the type of the entity under the drone.

**Execution time:** 1 tick

## Example

```python
if get_entity_type() == Entities.Grass:
    harvest()
```

**See also:** [Senses](../Unlocks/Senses.md)
