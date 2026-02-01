import functions
change_hat(Hats.Traffic_Cone) 
clear()
while True:
	for i in range (1,36):	
		functions.setWater()
			
		if can_harvest():
			#use_item(Items.Weird_Substance)
			harvest()			
		
		if get_pos_x() % 2 == 0 and get_pos_y() % 2 == 0:
			functions.plant_Tree(get_pos_x(),get_pos_y())
		elif get_pos_x() % 2 == 1 and get_pos_y() % 2 == 1:
			functions.plant_Tree(get_pos_x(),get_pos_y()) 
		
		#if get_ground_type() == Grounds.Grassland:
		#	use_item(Items.Fertilizer)
				
		if num_items(Items.Hay) < 19900:
			pass
		elif num_items(Items.Wood) < 9900:
			plant(Entities.Bush)
		else:
			if get_entity_type() != Entities.Tree:
				till()	
				plant(Entities.Carrot)
										

		functions.movePosition(5,0,East)	
		
		move(North)
			
			
				
	
