from moveTo import moveTo

clear()

def again():
	if (num_drones() == 1):
		moveTo(0, 0)
		harvest()
		get_cacti()

def get_cacti():
	def plantEast():
		
		for i in range(get_world_size()):
			for j in range(get_world_size() - 1):
				if measure(East) < measure():
					swap(East)
				move(East)
			move(East)
		again()
	
	def plantNorth():
		
		for _ in range(get_world_size()):
			if (get_ground_type() != Grounds.Soil):
				harvest()
				till()
			plant(Entities.Cactus)
			move(North)
		for i in range(get_world_size()):
			for j in range(get_world_size() - 1):
				if measure(North) < measure():
					swap(North)
				if measure(East) < measure():
					swap(East)
				move(North)
			move(North)
			
	for _ in range(get_world_size()):
		if spawn_drone(plantNorth):
			move(East)
	plantNorth()
	moveTo(0, get_world_size() - 1)
	for _ in range(get_world_size()):
		if spawn_drone(plantEast):
			move(South)
	plantEast()
	again()
	



if __name__ == "__main__":
	
	get_cacti()