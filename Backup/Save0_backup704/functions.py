def plant_Tree(pos_x, pos_y):
	if get_pos_x() == pos_x and get_pos_y() == pos_y:
		if get_entity_type() == Entities.Grass: 	
			plant(Entities.Tree)
		
def setWater():
	if get_water() <= 0.05:
		if num_items(Items.Water) > 0:			
			use_item(Items.Water)

def movePosition(pos_y, pos_y_limit, direction):
	if get_pos_y() % pos_y == 0 and get_pos_y() > pos_y_limit:
		move(direction)