# get_cost(thing)

Gets the cost of a thing.

If thing is an entity get the cost of planting it.
If thing is an unlock get the cost of unlocking it.

**Returns:** A dictionary with items as keys and numbers as values. Each item is mapped to how much of it is needed.
Returns `{}` when used on an upgradeable unlock that is already at the max level.

**Execution time:** 1 tick

## Example

```python
cost = get_cost(Unlocks.Carrots)
for item in cost:
    if num_items(item) < cost[item]:
        print("not enough items to unlock carrots")
```

**See also:** [Costs](../Unlocks/Costs.md)
