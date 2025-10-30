from moveTo import moveTo
from useWater import useWater
import Pumpkin_thread
import Carrot_thread

def put_drones():
	for x in range(get_world_size()):
		moveTo(x, 0)
		spawn_drone(Carrot_thread.form)
	Carrot_thread.form()


if __name__ == "__main__":
	clear()
	put_drones()