def get_wood():
	i = 0
	clear()
	while num_items(Items.Hay) > num_items(Items.Wood) / 2:
		i = i + 1
		harvest()
		if((get_pos_x() + get_pos_y()) % 2 == 0):
			plant(Entities.Tree)
		if(i == get_world_size()):
			move(East)
			move(North)
			i = 0
		else:
			move(North)
			
if __name__ == "__main__":
	get_wood()
