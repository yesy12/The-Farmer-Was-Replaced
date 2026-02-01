def plant_Tree(pos_x, pos_y):
	if get_pos_x() != pos_x and get_pos_y() != pos_y:
		return 
	if get_entity_type() != Entities.Grass: 	
		return
	plant(Entities.Tree)
		
def setWater():
	if get_water() >= 0.05 or num_items(Items.Water) < 0:
		return		
	use_item(Items.Water)

def moveNextLine():
	pos_y = get_world_size() - 1
	if get_pos_y() % pos_y == 0 and get_pos_y() > 0:
		move(East)