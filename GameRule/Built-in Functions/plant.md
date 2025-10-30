# plant(entity)

Spends the cost of the specified entity and plants it under the drone.
It fails if you can't afford the plant, the ground type is wrong or there's already a plant there.

**Returns:** `True` if it succeeded, `False` otherwise.

**Execution time:** 200 ticks if it succeeded, 1 tick otherwise.

## Example

```python
plant(Entities.Bush)
```
