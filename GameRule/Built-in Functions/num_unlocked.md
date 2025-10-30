# num_unlocked(thing)

Used to check if an unlock, entity, ground, item or hat is already unlocked.

**Returns:** `1 + the number of times thing has been upgraded` if thing is upgradable. Otherwise returns `1` if thing is unlocked, `0` otherwise.

**Execution time:** 1 tick

## Example

```python
plant(Entities.Bush)
n_substance = get_world_size() * num_unlocked(Unlocks.Mazes)
use_item(Items.Weird_Substance, n_substance)
```

**See also:** [Senses](../Unlocks/Senses.md)
