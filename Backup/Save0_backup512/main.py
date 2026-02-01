change_hat(Hats.Traffic_Cone) 
clear()
while True:
	for i in range (1,10):	
		if get_water() <= 0.05:
			use_item(Items.Water)
			
		if can_harvest():
			substance = get_world_size() * 2 **(num_unlocked(Unlocks.Mazes) -1)

				use_item(Items.Weird_Substance, substance)
			harvest()			
			
		if get_pos_x() == 0 and get_pos_y() == 0:
			if get_entity_type() == Entities.Grass:
				plant(Entities.Tree)	
				
		elif get_pos_x() == 0 and get_pos_y() == 2:
			if get_entity_type() == Entities.Grass:
				plant(Entities.Tree)	
				
		elif get_pos_x() == 2 and get_pos_y() == 0:
			if get_entity_type() == Entities.Grass:
				plant(Entities.Tree)					
				
		elif get_pos_x() == 2 and get_pos_y() == 2:
			if get_entity_type() == Entities.Grass:
				plant(Entities.Tree)	
		else:
			if get_ground_type() == Grounds.Grassland:
				use_item(Items.Fertilizer)
				
			if num_items(Items.Hay) < 1200:
				pass
			elif num_items(Items.Wood) < 1000:
				plant(Entities.Bush)
			else:
				till()
				plant(Entities.Carrot)
										


			
		if get_pos_y() % 2 == 0 and get_pos_y() > 0:
			move(East)		
		
		move(North)
			
			
				
	
