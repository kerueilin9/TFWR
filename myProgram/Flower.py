from moveTo import moveTo
from useWater import useWater

clear()

def get_flower():
	def plantNorth():
	
		for _ in range(get_world_size()):
			if (get_ground_type() != Grounds.Soil):
				harvest()
				till()
			plant(Entities.Sunflower)
			useWater()
			move(North)
		
		for i in range(15, 6, -1):
			for j in range(get_world_size()):
				if measure() == i:
					harvest()
				move(North)
		plantNorth()
	for _ in range(get_world_size()):
		if spawn_drone(plantNorth):
			move(East)
	plantNorth()

if __name__ == "__main__":
	get_flower()