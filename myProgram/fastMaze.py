from moveTo import moveTo


def check_for_treasure():
	if (get_entity_type() == Entities.Treasure):
		harvest()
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
	plant(Entities.Bush)
	substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)
	if check_for_treasure():
		get_treasure()
	
	def find_treasure():
		while True:
			x, y = get_pos_x(), get_pos_y()
			pos_tuple = (x, y)
			
			#if pos_tuple in visited:
				#return False
		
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
					get_treasure()
				else:
					return False
		
			if possible_new_paths.len() > 1:
				for direct in possible_new_paths:
					move(direct)
					spawn_drone(find_treasure)
					move(opposites[direct])
				return False
			elif possible_new_paths:
				move(possible_new_paths[0])
			
	find_treasure()
	

if __name__ == "__main__":
	get_treasure()