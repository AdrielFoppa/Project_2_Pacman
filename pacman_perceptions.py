import game_engine
import random

def dot_up(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] - visibility < 0 or game_state['grid'][pacman['y'] - visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']-visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
def dot_down(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['y'] + visibility >= game_state['grid_size'][1] or game_state['grid'][pacman['y'] + visibility][pacman['x']] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.DOT or game_state['grid'][pacman['y']+visibility][pacman['x']] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False


    
def dot_left(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] - visibility < 0 or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] - visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False
    
    
def dot_right(game_state, range=1):
    pacman = game_state['pacman']
    
    visibility = 0
    while(visibility < range):
        ##check how far we can see. This is limited by both range and walls
        if pacman['x'] + visibility >= game_state['grid_size'][0] or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.WALL:
            break
        else:
            if game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.DOT or game_state['grid'][pacman['y']][pacman['x'] + visibility] == game_engine.POWER_PELLET:
                return True
            visibility += 1
    return False

def ghost_frightened(game_state):
    #returns true if at least one ghost is frightened

    for ghost in game_state['ghosts']:
        if ghost['alive'] and ghost['scared']:
            return True
    return False

def wall_up(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == 0 or game_state['grid'][pacman['y'] - 1][pacman['x']] == game_engine.WALL:
        return True
    return False

def wall_down(game_state):
    pacman = game_state['pacman']
    
    if pacman['y'] == game_state['grid_size'][1]-1 or game_state['grid'][pacman['y'] + 1][pacman['x']] == game_engine.WALL:
        return True
    return False
'''
def wall_left(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == 0 or game_state['grid'][pacman['y']][pacman['x'] - 1] == game_engine.WALL:
        return True
    return False

def wall_right(game_state):
    pacman = game_state['pacman']
    
    if pacman['x'] == game_state['grid_size'][0]-1 or game_state['grid'][pacman['y']][pacman['x'] + 1] == game_engine.WALL:
        return True
    return False
'''
def noisy_sensor(percept, true_prob = (0.9,0.1)):
    #true_prob = (prob of true|true, prob of true|false)    
    if percept:
        return random.random() < true_prob[0]
    else:
        return random.random() < true_prob[1]

def noisy_ghost_position_sensor(game_state, ind_ghost, prob):
    #the sensor returns the accurate position of the ghost with probability prob
    #and a random valid position otherwise (excludes cells with walls and the ghost's current position)
    if random.random()<prob:
        return (game_state['ghosts'][ind_ghost]['x'], game_state['ghosts'][ind_ghost]['y'])
    else:
        candidates = game_state['valid_positions'][:]
        candidates.remove((game_state['ghosts'][ind_ghost]['x'], game_state['ghosts'][ind_ghost]['y']))
        return random.choice(candidates)


def noisy_ghost_position_sensor_v2(game_state, ind_ghost, prob, work_prob = 0.8):
    #the sensor returns the accurate position of the ghost with probability prob
    #and a random valid position otherwise (excludes cells with walls and the ghost's current position)
    if random.random()<work_prob:
        if random.random()<prob:
            return (game_state['ghosts'][ind_ghost]['x'], game_state['ghosts'][ind_ghost]['y'])
        else:
            candidates = game_state['valid_positions'][:]
            candidates.remove((game_state['ghosts'][ind_ghost]['x'], game_state['ghosts'][ind_ghost]['y']))
            return random.choice(candidates)
    return None

#copiado do projeto 1

import game_engine

DIRECTION_VECTORS = {
    'up':    (0, -1),
    'down':  (0, 1),
    'left':  (-1, 0),
    'right': (1, 0),
}

#absolute positions of pacman
#if pacman is facing up, the cell that represents its left is the the left of the map
# if pacman is facing down, the cell that represents its left is the right of the map
# if pacman is facing left, the cell that represents its left is the down of the map 
LEFT_OF = {
    'up': 'left',
    'right': 'up', 
    'down': 'right', 
    'left': 'down'}
#the same logic applies to the right of pacman
RIGHT_OF = {
    'up': 'right', 
    'right': 'down', 
    'down': 'left', 
    'left': 'up'}

REVERSE_DIRECTION = {
    'up': 'down', 
    'down': 'up', 
    'left': 'right', 
    'right': 'left'}


def wall_ahead(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    dx, dy = DIRECTION_VECTORS[direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right in front of pacman
    #check if the cell in front of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        #print(f"Wall ahead! ")
        return True
    return False

def wall_left(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    left_direction = LEFT_OF[direction]  #identify the direction that represents the left of pacman
    dx, dy = DIRECTION_VECTORS[left_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell left of pacman
    #check if the cell left of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        return True
    #print("no wall left")
    return False

def wall_right(game_state):
    pacman = game_state['pacman'] #Identify the pacman
    direction = pacman['direction'] or 'right'   #identify the direction pacman is facing
    right_direction = RIGHT_OF[direction]  #identify the direction that represents the right of pacman
    dx, dy = DIRECTION_VECTORS[right_direction]

    width, height = game_state['grid_size'] #knows the size of the map 
    x, y = pacman['x'] + dx, pacman['y'] + dy #first cell right of pacman
    #check if the cell right of pacman is a wall 
    if 0 <= x < width and 0 <= y < height and game_state['grid'][y][x] == game_engine.WALL:
        return True
    #print("no wall right")
    return False

def objects_in_direction(game_state, direction, range=1):
    pacman = game_state['pacman']
    new_direction = direction
    if direction == 'forward':
        new_direction = pacman['direction'] or 'right'
    elif direction == 'backward':
        new_direction = REVERSE_DIRECTION[pacman['direction'] or 'right']
    elif direction == 'left':
        new_direction = LEFT_OF[pacman['direction'] or 'right']
    elif direction == 'right':
        new_direction = RIGHT_OF[pacman['direction'] or 'right']

    dx, dy = DIRECTION_VECTORS[new_direction]

    objects = []
    step = 1
    while((range == 0 or step <= range) and 0 <= pacman['x'] + dx * step < game_state['grid_size'][0] and 0 <= pacman['y'] + dy * step < game_state['grid_size'][1] and game_state['grid'][pacman['y'] + dy * step][pacman['x'] + dx * step] != game_engine.WALL):
        x = pacman['x'] + dx * step
        y = pacman['y'] + dy * step
        if game_state['grid'][y][x] == game_engine.DOT:
            objects.append('DOT')
        elif game_state['grid'][y][x] == game_engine.POWER_PELLET:
            objects.append('POWER_PELLET')
        for ghost in game_state['ghosts']:
            if ghost['alive'] and ghost['x'] == x and ghost['y'] == y:
                if ghost['scared']:
                    objects.append('SCARED_GHOST')
                else:
                    objects.append('ENEMY_GHOST')
        step += 1
    return objects

def dot_ahead_in_direction(game_state, direction, range=1):
    objects = objects_in_direction(game_state, direction, range)
    return 'DOT' in objects

def power_pellet_ahead_in_direction(game_state, direction, range=1):
    objects = objects_in_direction(game_state, direction, range)
    return 'POWER_PELLET' in objects

def pellet_ahead_in_direction(game_state, direction, range=1):
    objects = objects_in_direction(game_state, direction, range)
    return 'DOT' in objects or 'POWER_PELLET' in objects

def enemy_ghost_ahead_in_direction(game_state, direction, range=1):
    objects = objects_in_direction(game_state, direction, range)
    return 'ENEMY_GHOST' in objects

def scared_ghost_ahead_in_direction(game_state, direction, range=1):
    objects = objects_in_direction(game_state, direction, range)
    return 'SCARED_GHOST' in objects

def cells_in_direction(game_state, direction, range=1):
    pacman = game_state['pacman']
    new_direction = direction
    if direction == 'forward':
        new_direction = pacman['direction'] or 'right'
    elif direction == 'backward':
        new_direction = REVERSE_DIRECTION[pacman['direction'] or 'right']
    elif direction == 'left':
        new_direction = LEFT_OF[pacman['direction'] or 'right']
    elif direction == 'right':
        new_direction = RIGHT_OF[pacman['direction'] or 'right']

    dx, dy = DIRECTION_VECTORS[new_direction]

    cells = []
    step = 1
    while((range == 0 or step <= range) and 0 <= pacman['x'] + dx * step < game_state['grid_size'][0] and 0 <= pacman['y'] + dy * step < game_state['grid_size'][1] and game_state['grid'][pacman['y'] + dy * step][pacman['x'] + dx * step] != game_engine.WALL):
        x = pacman['x'] + dx * step
        y = pacman['y'] + dy * step
        cells.append((x, y))
        step += 1
    return cells

def ghost_position_probability(game_state, x, y):
    valid_positions = game_state['valid_positions']
    pos_indx = valid_positions.index((x, y))
    belief = game_state['pacman']['model']['belief']
    probability = belief[pos_indx]
    return probability

def ghost_prob_ahead_in_direction(game_state, direction, range=1, threshold=0.5):
    cells = cells_in_direction(game_state, direction, range)
    probability = 0
    for cell in cells:
        probability += ghost_position_probability(game_state, cell[0], cell[1])
    return probability > threshold


def score_bit0(game_state):
    return game_state['score'] % 2 == 1

def score_bit1(game_state):
    return game_state['score'] % 4 >= 2

def ghost_was_eaten(game_state, saved):
    return (game_state['score'] - saved) % 4 >= 2