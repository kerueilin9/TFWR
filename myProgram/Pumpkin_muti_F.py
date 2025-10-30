from moveTo import moveTo
from useWater import useWater
import Pumpkin_thread
import Carrot_thread

def get_drones_pos(times, s):
	drones_pos = set()
	for x in range(times):
		for y in range(times):
			drones_pos.add((x*s, y*s))
			
	return drones_pos

def put_drones():
	size = Pumpkin_thread.worldS
	times = get_world_size() // (size + 1)
	drones_pos = get_drones_pos(times, size + 1)
	
	for x, y in drones_pos:
		moveTo(x, y)
		spawn_drone(Pumpkin_thread.get_pumpkin)
	
	for x in range(times*(size + 1) - 1, get_world_size()):
		moveTo(x, 0)
		spawn_drone(Carrot_thread.form)
	
if __name__ == "__main__":
	clear()
	put_drones()