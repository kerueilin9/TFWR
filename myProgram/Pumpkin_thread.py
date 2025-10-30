from moveTo import moveTo
from useWater import useWater

worldS = 6

def get_pumpkin():
	
	startPosX = get_pos_x()
	startPosY = get_pos_y()
	
	opposites = {
		North: South,
		South: North,
		East: West,
		West: East
	}
	
	#worldS = 7
	
	xL = []
	yL = []
	
	def plant_pumpkin():
		
		#moveTo(startPosX, startPosY)
		
		dirc = North
		badP = set()
		i = 0
		
		while True:
			
			i += 1
			
			if get_ground_type() != Grounds.Soil:
				if can_harvest():
					harvest()
				till()
			
			if get_entity_type() == Entities.Dead_Pumpkin:
				badP.add((get_pos_x(), get_pos_y()))
			useWater()
			plant(Entities.Pumpkin)
			
			if i % worldS == 0:
				move(East)
				dirc = opposites[dirc]
			else:
				move(dirc)
				
			if i % worldS**2 == 0:
				if worldS%2 != 0:
					dirc = opposites[dirc]
				moveTo(startPosX, startPosY)
				#print(badP)
				if badP.len() != 0:
					break
					
		while True:
			current_bad_spots = list(badP)
			
			for x, y in current_bad_spots:
				moveTo(x, y)
				if get_entity_type() == Entities.Pumpkin:
					badP.remove((x, y))
					#print("good")
				else:
					useWater()
					plant(Entities.Pumpkin)
			do_a_flip()
			if badP.len() == 0:
				moveTo(startPosX, startPosY)
				harvest()
				plant_pumpkin()
				
	plant_pumpkin()




if __name__ == "__main__":
	clear()
	get_pumpkin()