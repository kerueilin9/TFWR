def useWater():
	while get_water() < 0.85:
		use_item(Items.Water)
		
if __name__ == "__main__":
	useWater()		