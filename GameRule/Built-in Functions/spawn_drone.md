spawn_drone(function)
Spawns a new drone in the same position as the drone that ran the spawn_drone(function) command. The new drone then begins executing the specified function. After it is done, it will disappear automatically.

returns the handle of the new drone or None if all drones are already spawned.

takes 200 ticks to execute if a drone was spawned, 1 otherwise.

example:
def harvest*column():
for * in range(get_world_size()):
harvest()
move(North)

while True:
if spawn_drone(harvest_column):
move(East)

For more related information see: <u><link="docs/unlocks/megafarm.md">Megafarm</link></u>
