import game_engine
import pacman_perceptions
import numpy as np

#ACTIONS
def up(game_state):
    game_engine.set_pacman_direction(game_state,'up')
    
def down(game_state):
    game_engine.set_pacman_direction(game_state,'down')
    
def left(game_state):
    game_engine.set_pacman_direction(game_state,'left')
    
def right(game_state):
    game_engine.set_pacman_direction(game_state,'right')

def move_forward(game_state):
    pacman = game_state['pacman']
    direction = pacman['direction'] or 'right'
    game_engine.set_pacman_direction(game_state, direction)

def turn_left(game_state):
    pacman = game_state['pacman']
    direction = pacman['direction'] or 'right'
    left_direction = pacman_perceptions.LEFT_OF[direction]
    game_engine.set_pacman_direction(game_state, left_direction)

def turn_right(game_state):
    pacman = game_state['pacman']
    direction = pacman['direction'] or 'right'
    right_direction = pacman_perceptions.RIGHT_OF[direction]
    game_engine.set_pacman_direction(game_state, right_direction)

def reverse(game_state):
    REVERSE_DIRECTION = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
    pacman = game_state['pacman']
    direction = pacman['direction'] or 'right'
    reverse_direction = REVERSE_DIRECTION[direction]
    game_engine.set_pacman_direction(game_state, reverse_direction)

def reset_belief(game_state):
    model = game_state['pacman']['model']
    ghost = game_state['ghosts'][0]
    start = game_state['valid_positions'].index((ghost['start_x'], ghost['start_y']))
    at_start = np.zeros(model['num_states'])
    at_start[start] = 1
    model['belief'] = 0.5 * at_start + 0.5 * (at_start @ model['T'])