from moveTo import moveTo


def check_for_treasure():
	if (get_entity_type() == Entities.Treasure):
		return True
	return False

def get_treasure():
	
	visited = set()
	
	vectors = {
		North: (0, 1),
		East: (1, 0),
		South:  (0, -1),
		West:  (-1, 0)
	}
	
	opposites = {
		North: South,
		South: North,
		East: West,
		West: East
	}
	
	clear()
	moveTo(0, 0)
	plant(Entities.Bush)
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)
	
	def find_treasure():
		x, y = get_pos_x(), get_pos_y()
		pos_tuple = (x, y)
		
		if pos_tuple in visited:
			return False # 已經來過了，這條路是錯的，回溯
	
		visited.add(pos_tuple)
	
		is_dead_end = True
		
		possible_new_paths = []
		for direction in vectors:
			if can_move(direction):
				dr, dc = vectors[direction]
				next_pos = (x + dr, y + dc)
				
				if next_pos not in visited:
					is_dead_end = False
					possible_new_paths.append(direction)
	
		if is_dead_end:
			if check_for_treasure():
				harvest()
				return True
			else:
				return False
	
		for direction in possible_new_paths:
			
			move(direction)
			
			if find_treasure():
				return True 
				
			move(opposites[direction]) 
	
		return False # 這個分支 (包含所有子分支) 都沒有寶藏
	find_treasure()
	

if __name__ == "__main__":
	while True:
		get_treasure()