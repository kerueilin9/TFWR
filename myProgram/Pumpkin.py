def get_Pumpkin(size):
	clear()
	total = size**2
	count = 0
	i = 0
	while num_items(Items.Pumpkin) < num_items(Items.Carrot):
		i = i + 1
		if(get_ground_type() != Grounds.Soil): 
			harvest()
			till()
		if((get_pos_x() < size) and (get_pos_y() < size)):
			if(get_entity_type() == Entities.Pumpkin): 
				count = count + 1
			else:
				harvest()
			plant(Entities.Pumpkin)
			if((get_pos_x() == 0) and (get_pos_y() == 0)):
				if(count == total):
					harvest()
					plant(Entities.Pumpkin)
					count = 0
				else:
					count = 0
		elif(get_pos_x() < get_world_size() - 1):
			harvest()
			plant(Entities.Carrot)
		else:
			harvest()
			plant(Entities.Sunflower)
			
		if(i % get_world_size() == 0):
			move(East)
			move(North)
		else:
			move(North)
			
if __name__ == "__main__":
	get_Pumpkin(6)


