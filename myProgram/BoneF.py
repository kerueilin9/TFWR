from moveTo import moveTo

def myMove(dirc):
	global back
	global d_length
	global n_x
	global n_y
	
	move(dirc)
	if (get_pos_x(), get_pos_y()) == (n_x, n_y):
		d_length = d_length + 1
		if d_length == (get_world_size()**2) - 1:
			get_bones()
		n_x, n_y = measure()
	if n_x <= get_pos_x():
		back = True
	else:
		back = False

def get_bones():
	
	global back
	global d_length
	global n_x
	global n_y
	
	d_length = 1
	back = False
	clear()
	change_hat(Hats.Dinosaur_Hat)
	n_x, n_y = measure()

	opposites = {
		North: South,
		South: North,
		East: West,
		West: East
	}
	
	i = 0
	dirc = North
	while True:
		i = i + 1
		harvest()
		if(i % (get_world_size()) == 0):
			i = 1
			myMove(East)
			dirc = opposites[dirc]
		else:
			myMove(dirc)
			
		if get_pos_y() == 1 and back and get_pos_x() % 2 == 1:
			myMove(South)
			n = get_pos_x()
			for _ in range(n):
				myMove(West)
			dirc = North
			i = 0
			back = False
	
if __name__ == "__main__":
	#set_world_size(32)
	get_bones()