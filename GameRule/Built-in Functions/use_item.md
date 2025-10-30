# use_item(item, n=1)

Attempts to use the specified item n times. Can only be used with some items including `Items.Water`, `Items.Fertilizer`.

**Returns:** `True` if an item was used, `False` otherwise.

**Execution time:** 200 ticks if it succeeded, 1 tick otherwise.

## Example

```python
use_item(Items.Fertilizer)
```

**See also:** [Watering](../Unlocks/Watering.md)
