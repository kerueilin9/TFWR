<line-height=50%><size=40px>Mazes</size>
</line-height>
Items.Weird_Substance, which is obtained by <u><link="docs/unlocks/fertilizer.md">fertilizing</link></u> plants, has a strange effect on bushes. If the drone is over a bush and you call use_item(Items.Weird_Substance, amount) the bush will grow into a maze of hedges.
The size of the maze depends on the amount of Items.Weird_Substance used (the second argument of the use_item() call).
Without maze upgrades, using n Items.Weird_Substance will result in a nxn maze. Each maze upgrade level doubles the treasure, but it also doubles the amount of Items.Weird_Substance needed.
So to make a full field maze:

plant(Entities.Bush)
substance = get_world_size() \* 2\*\*(num_unlocked(Unlocks.Mazes) - 1)
use_item(Items.Weird_Substance, substance)

For some reason the drone can't fly over the hedges, even though they don't look that high.

There is a treasure hidden somewhere in the hedge. Use harvest() on the treasure to receive gold equal to the area of the maze. (For example, a 5x5 maze will yield 25 gold.)

If you use harvest() anywhere else the maze will simply disappear.

get_entity_type() is equal to Entities.Treasure if the drone is over the treasure and Entities.Hedge everywhere else in the maze.

Mazes do not contain any loops unless you reuse the maze (see below how to reuse a maze). So there is no way for the drone to end up in the same position again without going back.

You can check if there is a wall by trying to move through it.
move() returns True if it succeeded and False otherwise.

can_move() can be used to check if there is a wall without moving.

If you have no idea how to get to the treasure, take a look at Hint 1. It shows you how to approach a problem like this.

Using measure() anywhere in the maze returns the position of the treasure.
x, y = measure()

For an extra challenge you can also reuse the maze by using the same amount of Items.Weird_Substance on the treasure again.
This will increase the amount of gold in the treasure by one full maze and move it to a random position in the maze.

Each time the treasure is moved, some of the maze's walls may be randomly removed. So reused mazes can contain loops.

Note that loops in the maze make it much more difficult because it means that you can get to the same location again without moving back.
Reusing a maze doesn't give you more gold than just harvesting and spawning a new maze.
This is 100% an extra challenge that you can just skip.
It's only worth it if the extra information and the shortcuts help you solve the maze faster.

The treasure can be relocated up to 300 times. After that, using weird substance on the treasure won't increase the gold in it anymore and it won't move anymore.
