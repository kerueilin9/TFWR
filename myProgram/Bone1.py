from moveTo import moveTo

def get_bones():
	
	clear()
	change_hat(Hats.Dinosaur_Hat)
	
	opposites = {
		North: South,
		South: North,
		East: West,
		West: East
	}
	
	i = 0
	dirc = North
	next_x, next_y = measure()
	while True:
		if (get_pos_x() == next_x) and (get_pos_y() == next_y):
			next_x, next_y = measure()
		tempXY = (get_pos_x(), get_pos_y())
		moveTo(next_x, next_y)
		currXY = (get_pos_x(), get_pos_y())
		if (tempXY == currXY):
			get_bones()
		
		
			


if __name__ == "__main__":
	get_bones()