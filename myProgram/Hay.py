def get_Hay():
	while num_items(Items.Hay) < num_items(Items.Wood):
		for i in range(get_world_size() - 1):
			if(can_harvest()):
				harvest()
			else:
				till()
			move(North)
		if(can_harvest()):
			harvest()
		else:
			till()
		move(East)
if __name__ == "__main__":
	get_Hay()