from moveTo import moveTo

def get_fertilizer():
	i = 0
	clear()
	while True:
		i = i + 1
		
		use_item(Items.Fertilizer)
		harvest()
		
		if(i % get_world_size() == 0):
			move(East)
			move(North)
		else:
			move(North)

	
	
	
if __name__ == "__main__":
	get_fertilizer()