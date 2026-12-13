import game_engine
import pacman_perceptions
import actions as action

memory = {'game': None, 'LP': 0, 'PC': 0, 'PS': 'R'}

def old_version(game_state): #same as v7 but with memory
    '''
    0. A prioridade é ir atras das power pellets
        0.1. Se vir uma power pellet em um dos lados seguir em direcao a ela     
    1. Se vir um fantasma a frente em modo normal:
        1.1. Verifica se pode escapar para um dos dois lados se nao houver fantasmas em 5 casas
        1.2. Senao vai para a direcao oposta
    2. Senão, se vir uma pellet ou Power Pellet a frente, segue na direção dele.
    3. Senao, se vir uma pellet em um dos dois lados vira na direcao dela
    4. Senão, verifica se esta preso em um ciclo muito tempo e entra na primeira curva disponivel
    5. Senão, se não houver parede à frente, continua em frente.
    6. Senão, vira para a primeira direção livre, nesta ordem: direita, esquerda, traz.

    perceptions:
    EG = enemy ghost forward (range=5)
    EGL = Enemy ghost left   (range=5)
    EGR = Enemy ghost right  (range=5)
    PPL = power pellet left  (range=5)
    PPR = power pellet right (range=5)
    WF = wall forward        (range=1)
    WL = wall left           (range=1)
    WR = wall right          (range=1)
    P = pellet forward       (range=until it hits the next wall)
    PR = pellet right        (range=1)
    PL = pellet left         (range=1)

    perceptions from memory:
    LP = actions since Last Pellet eaten (Initial value = 0)
    PS = Prefered Side                   (initial value = 'R')
    PC = score of the Previous Cycle     (initial value = 0)
    ST = Stuck                           (LP>=30)
    SI  = Score Increased                (current score > PC)
    PSR = PS=R
    PSL = PS=L

    memory actions:
    RLP = Reset LP        (LP = 0)
    ILP = Increment LP    (LP = LP + 1)
    UPC = Update PC       (PC = current score)
    SL  = Set PS to L
    SR  = Set PS to R

    actions:
    MF = move forward
    TL = Turn left
    TR = Turn Right
    R = Reverse

    System production:
    M1 -  SI                    -> RLP
    M2 - ¬SI                    -> ILP
    M3 -  true                  -> UPC

    1 -  PPR, ¬EGR              -> TR
    2 -  PPL, ¬EGL              -> TL
    3 -  EG, ¬WR, ¬EGR          -> TR
    4 -  EG, ¬WL, ¬EGL          -> TL
    5 -  EG                     -> R
    6 -  P                      -> MF
    7 -  PR                     -> TR
    8 -  PL                     -> TL
    9 -  ST, ¬WR, PSR, ¬EGR    -> TR, SL
    10 - ST, ¬WL, PSL, ¬EGL    -> TL, SR
    11 - ¬WF                    -> MF
    12 - ¬WR, ¬EGR              -> TR
    13 - ¬WL, ¬EGL              -> TL
    14 - else                   -> R
    '''

    #restart 
    if memory['game'] is not game_state:
        memory['game'] = game_state
        memory['LP'] = 0
        memory['PC'] = 0
        memory['PS'] = 'R'

    #check if the the score changes
    if game_state['score'] > memory['PC']:
        memory['LP'] = 0 #restart to 0 
    else:
        memory['LP'] += 1 #increase 1
    
    memory['PC'] = game_state['score'] #update the value
    stuck = memory['LP'] >= 30 #if LP >= 30 return true, which means it is stuck
    PSR = memory['PS'] == 'R' #if PS is R return true, which means it prefers right
    PSL = memory['PS'] == 'L' #if PS is L return true, which means it prefers left

    # 1 - PPR, ¬EGR -> TR
    if(pacman_perceptions.power_pellet_ahead_in_direction(game_state, 'right', 5) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'right', 5)):
        action.turn_right(game_state)
    # 2 - PPL, ¬EGL -> TL
    elif(pacman_perceptions.power_pellet_ahead_in_direction(game_state, 'left', 5) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'left', 5)):
        action.turn_left(game_state)
    # 3 - EG, ¬WR, ¬EGR -> TR
    elif(pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'forward', 5) and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'right', 5)):
        action.turn_right(game_state)
    # 4 - EG, ¬WL, ¬EGL -> TL
    elif(pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'forward', 5) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'left', 5)):
        action.turn_left(game_state)
    # 5 - EG -> R
    elif(pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'forward', 5)):
        action.reverse(game_state)
    # 6 - P -> MF
    elif(pacman_perceptions.pellet_ahead_in_direction(game_state, 'forward', 0)):
        action.move_forward(game_state)
    # 7 - PR -> TR
    elif(pacman_perceptions.dot_ahead_in_direction(game_state, 'right', 5) and pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'right', 5)):
        action.turn_right(game_state)
    # 8 - PL -> TL
    elif(pacman_perceptions.dot_ahead_in_direction(game_state, 'left', 5) and pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'left', 5)):
        action.turn_left(game_state)
    # 9 - ST, ¬WF, PSR, ¬EGR -> TR, SL
    elif stuck and PSR and not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'right', 5):
        action.turn_right(game_state)
        memory['PS'] = 'L'
    # 10 - ST, ¬WF, PSL, ¬EGL -> TL, SR
    elif stuck and PSL and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'left', 5):
        action.turn_left(game_state)
        memory['PS'] = 'R'
    # 11 - ¬WF -> MF
    elif(not pacman_perceptions.wall_ahead(game_state)):
        action.move_forward(game_state)
    # 12 - ¬WR, ¬EGR -> TR
    elif(not pacman_perceptions.wall_right(game_state) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'right', 5)):
        action.turn_right(game_state)
    # 13 - ¬WL, ¬EGL -> TL
    elif(not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'left', 5)):
        action.turn_left(game_state)
    # 14 - else -> R
    else:
        action.reverse(game_state)



memory3 = {'game': None, 'N': 0}

def counter_full():
    return memory3['N'] == 7        # True ou False

def reset_counter():
    memory3['N'] = 0

def increment_counter():
    memory3['N'] = min(memory3['N'] + 1, 7)

def v1(game_state):
    '''    
    Perceptions:
    EG -> Enemy Ghost
    PL -> Pellet Left
    P -> Pellet/Power Pellet ahead
    PR -> Pellet Right
    WF -> Wall Forward
    WL -> Wall Left
    WR -> Wall Right
    N -> Counter

    Actions:
    R -> Reverse
    TL -> Turn Left
    TR -> Turn Right
    MF -> Move Forward
    Z -> Restart counter
    I -> Increment Counter

    System Production:
    1  - EG                  -> R
    2  - PL                  -> TL, Z
    3  - P                   -> MF, Z
    4  - PR                  -> TR, Z
    5  - N, ¬WR            -> TR, Z
    6  - N, ¬WL            -> TL, Z
    7  - ¬WF, ¬WL, ¬WR       -> TL, I
    8  - ¬WF                 -> MF, I
    9  - ¬WR                 -> TR, I
    10 - ¬WL                 -> TL, I
    11 - else                -> R,  I
    '''
    # jogo novo: zera a memória
    if memory3['game'] is not game_state:
        memory3['game'] = game_state
        reset_counter()
        

    # 1 - EG -> R
    if pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'forward', 5, 0.5):
        action.reverse(game_state)
    # 2 - PL -> TL, RN
    elif pacman_perceptions.pellet_ahead_in_direction(game_state, 'left', 5):
        action.turn_left(game_state)
        reset_counter()
    # 3 - P -> MF, RN
    elif pacman_perceptions.pellet_ahead_in_direction(game_state, 'forward', 0):
        action.move_forward(game_state)
        reset_counter()
    # 4 - PR -> TR, RN
    elif pacman_perceptions.pellet_ahead_in_direction(game_state, 'right', 5):
        action.turn_right(game_state)
        reset_counter()
    # 5 - N7, ¬WR -> TR, RN
    elif counter_full() and not pacman_perceptions.wall_right(game_state):
        action.turn_right(game_state)
        reset_counter()
    # 6 - N7, ¬WL -> TL, RN
    elif counter_full() and not pacman_perceptions.wall_left(game_state):
        action.turn_left(game_state)
        reset_counter()
    # 7 - ¬WF, ¬WL, ¬WR -> TL, IN
    elif not pacman_perceptions.wall_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.wall_right(game_state):
        action.turn_left(game_state)
        increment_counter()
    # 8 - ¬WF -> MF, IN
    elif not pacman_perceptions.wall_ahead(game_state):
        action.move_forward(game_state)
        increment_counter()
    # 9 - ¬WR -> TR, IN
    elif not pacman_perceptions.wall_right(game_state):
        action.turn_right(game_state)
        increment_counter()
    # 10 - ¬WL -> TL, IN
    elif not pacman_perceptions.wall_left(game_state):
        action.turn_left(game_state)
        increment_counter()
    # 11 - else -> R, IN
    else:
        action.reverse(game_state)
        increment_counter()

def v2(game_state):
    '''
    Perceptions:
        EG   Enemy ghost likely ahead: belief in the next 5 cells ahead > 0.5
        GE   Ghost eaten: score rose by 10 or more since the previous step (current score - S) % 4
        P    Pellet or power pellet ahead, up to the next wall
        PL   Pellet or power pellet to the left, up to 5 cells
        PR   Pellet or power pellet to the right, up to 5 cells
        WF   Wall immediately ahead
        WL   Wall immediately to the left
        WR   Wall immediately to the right

    Memory (initially 0):
        N    3-bit counter of consecutive steps with no pellet in sight
        S    2 bits: score of the previous step, % 4
        N7   True when N has reached its maximum (7)

    Actions:
        MF   Move forward
        TL   Turn left
        TR   Turn right
        R    Reverse
        RN   Reset N
        IN   Increment N (stops at 7)
        SS   Save score: S = current score % 4
        RB   Reset belief: move it to the ghost's start cell and its neighbours

    Memory rules (both are checked on every step, in this order):
        M1   GE                  -> RB
        M2   true                -> SS

    Movement rules:
         1   EG                  -> R
         2   PL                  -> TL, RN
         3   P                   -> MF, RN
         4   PR                  -> TR, RN
         5   N7, ¬WR             -> TR, RN
         6   N7, ¬WL             -> TL, RN
         7   ¬WF, ¬WL, ¬WR       -> TL, IN
         8   ¬WF                 -> MF, IN
         9   ¬WR                 -> TR, IN
        10   ¬WL                 -> TL, IN
        11   else                -> R,  IN
    '''
    # New Game restart the memory
    if memory3['game'] is not game_state:
       memory3['game'] = game_state
       reset_counter()
       memory3['S'] = 0

    # M1 - GE -> RB
    if pacman_perceptions.ghost_was_eaten(game_state, memory3['S']):
       action.reset_belief(game_state)
    # M2 - true -> S
    memory3['S'] = 2 * pacman_perceptions.score_bit1(game_state) + pacman_perceptions.score_bit0(game_state)

    # 1 - EG -> R
    if pacman_perceptions.ghost_prob_ahead_in_direction(game_state, 'forward', 5, 0.5):
        action.reverse(game_state)
    # 2 - PL -> TL, RN
    elif pacman_perceptions.pellet_ahead_in_direction(game_state, 'left', 5):
        action.turn_left(game_state)
        reset_counter()
    # 3 - P -> MF, RN
    elif pacman_perceptions.pellet_ahead_in_direction(game_state, 'forward', 0):
        action.move_forward(game_state)
        reset_counter()
    # 4 - PR -> TR, RN
    elif pacman_perceptions.pellet_ahead_in_direction(game_state, 'right', 5):
        action.turn_right(game_state)
        reset_counter()
    # 5 - N7, ¬WR -> TR, RN
    elif counter_full() and not pacman_perceptions.wall_right(game_state):
        action.turn_right(game_state)
        reset_counter()
    # 6 - N7, ¬WL -> TL, RN
    elif counter_full() and not pacman_perceptions.wall_left(game_state):
        action.turn_left(game_state)
        reset_counter()
    # 7 - ¬WF, ¬WL, ¬WR -> TL, IN
    elif not pacman_perceptions.wall_ahead(game_state) and not pacman_perceptions.wall_left(game_state) and not pacman_perceptions.wall_right(game_state):
        action.turn_left(game_state)
        increment_counter()
    # 8 - ¬WF -> MF, IN
    elif not pacman_perceptions.wall_ahead(game_state):
        action.move_forward(game_state)
        increment_counter()
    # 9 - ¬WR -> TR, IN
    elif not pacman_perceptions.wall_right(game_state):
        action.turn_right(game_state)
        increment_counter()
    # 10 - ¬WL -> TL, IN
    elif not pacman_perceptions.wall_left(game_state):
        action.turn_left(game_state)
        increment_counter()
    # 11 - else -> R, IN
    else:
        action.reverse(game_state)
        increment_counter()