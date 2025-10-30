def moveTo(x, y):
	if (y - get_pos_y()) >= 0:
		for i in range(y - get_pos_y()):
			move(North)
	else:
		for i in range(get_pos_y() - y):
			move(South)
	if (x - get_pos_x()) >= 0:
		for i in range(x - get_pos_x()):
			move(East)
	else:
		for i in range(get_pos_x() - x):
			move(West)

