import moveTo

def get_all():
	moveTo.moveTo(0, 0)
	pumpkin_size = get_world_size() // 2
	total = pumpkin_size**2
	count = 0
	i = 0
	L = []
	while True:
		i = i + 1
		if(get_ground_type() != Grounds.Soil and get_pos_x() < pumpkin_size): 
			harvest()
			till()
		if((get_pos_x() < pumpkin_size) and (get_pos_y() < pumpkin_size)):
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
		#Carrot
		elif(get_pos_x() < get_world_size() - 11):
			harvest()
			if (get_ground_type() != Grounds.Soil): 
				till()
			plant(Entities.Carrot)
		# Hay
		elif(get_pos_x() < (pumpkin_size*3) // 2 - 1):
			if (get_ground_type() == Grounds.Soil): 
				till()
			harvest()
		#Tree & Hay
		elif(get_pos_x() < get_world_size() - 1):
			if (get_ground_type() == Grounds.Soil): 
				till()
			harvest()
			if((get_pos_x() + get_pos_y()) % 2 == 0):
				plant(Entities.Tree)
		#Sunflower
		else:
			# print(L.len())
			if (L.len() == get_world_size()):
				for p in range(9):
					for j in range(L.len()):
						if(L[j] == 15 - p):
							moveTo.moveTo(get_world_size() - 1, j)
							harvest()
							L[j] = 0
				L = []
				moveTo.moveTo(get_world_size() - 1, 0)
			if(get_ground_type() != Grounds.Soil):
				till()
			plant(Entities.Sunflower)
			L.append(measure())
			
		if(i % get_world_size() == 0):
			move(East)
			move(North)
		else:
			move(North)
			
if __name__ == "__main__":
	get_all()


	