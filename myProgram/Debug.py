from moveTo import moveTo

def harvest_column():
	for _ in range(get_world_size()):
		if (num_items(Items.Fertilizer) > 10):
			use_item(Items.Fertilizer)
		harvest()
		move(North)

def get_hay():
	while True:
		if spawn_drone(harvest_column):
			move(East)
	

if __name__ == "__main__":
	clear()
	get_hay()