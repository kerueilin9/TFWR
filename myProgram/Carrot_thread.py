from useWater import useWater

def form():
	while True:
		if(get_ground_type() == Grounds.Grassland):
			harvest()
			till()
		if can_harvest():
			harvest()
		useWater()
		plant(Entities.Carrot)
		move(North)
			
if __name__ == "__main__":
	form()