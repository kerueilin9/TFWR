def get_Carrot():
	while num_items(Items.Carrot) < num_items(Items.Wood):
		for i in range(get_world_size() - 1):
			if(get_ground_type() == Grounds.Grassland):
				till()
			harvest()
			plant(Entities.Carrot)
			move(North)
		if(get_ground_type() == Grounds.Grassland):
			till()
		harvest()
		plant(Entities.Carrot)
		move(East)
		if(num_items(Items.Wood) <= 1000 or num_items(Items.Hay) <= 1000):
			break
			
if __name__ == "__main__":
	get_Carrot()