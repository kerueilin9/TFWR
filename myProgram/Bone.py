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
	while True:
		i = i + 1
		harvest()
		
		if(i % get_world_size() == 0):
			move(East)
			dirc = opposites[dirc]
		else:
			move(dirc)
		
			


if __name__ == "__main__":
	get_bones()