import csv
import game_engine
import agents
import numpy as np
import versions
if __name__ == "__main__":
    #ghost order: 'Blinky', 'Pinky', 'Inky', 'Clyde'

    #Test
    #pacman_policy = agents.keyboard_controller #use the arrow keys to control pacman
    #ghost_policies = [agents.random_walk for _ in range(4)] 
    #frightened_ghost_policies = [agents.random_walk for _ in range(4)]
    #game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file='maps/originalClassic-single-ghost.txt')

    #---TP2---
    map_file='maps/originalClassic-single-ghost.txt'
    #ghost_true_prob = 0.5 # probability of the ghost sensor yielding an accurate reading
    n_experiments = 1

    rows = []
    version_name = 'v2_full'

    true_probs = [0.5, 0.7, 0.9] #chance of sensor tell the truth 
    dont_fail_probs = [1]
    #dont_fail_probs = [ 0.5, 0.7, 1] #,  chance of sensor tell something (extra challenge) set to [1] if want to deactivate
    
    for ghost_true_prob in true_probs:
        for dont_fail_prob in dont_fail_probs:
            print(f"Running {n_experiments} experiments with true_prob = {ghost_true_prob}, dont_fail_prob = {dont_fail_prob}")
            score = np.zeros(n_experiments)
            results = []
            for i in range(n_experiments):
                pacman_policy = agents.pacmanHMM
                ghost_policies = [agents.blinky_agent, agents.pinky_agent, agents.inky_agent, agents.clyde_agent]
                frightened_ghost_policies = [agents.random_walk for _ in range(4)]
                score[i], result = game_engine.main(pacman_policy, ghost_policies, frightened_ghost_policies, map_file=map_file, ghost_true_prob=ghost_true_prob, dont_fail_prob=dont_fail_prob)
                results.append(result)
            wins = results.count('won')
            print(f"Win rate: {100 * wins / n_experiments}%")
            print("Losses:", results.count('lost'), "Loops:", results.count('loop'))
            print(f"Average score of {n_experiments} experiments: ", np.mean(score))
            print(f"Standard deviation of {n_experiments} experiments: ", np.std(score))

            #saves the answer
    #         rows.append({
    #                 'version': version_name,
    #                 'true_prob': ghost_true_prob,
    #                 'dont_fail_prob': dont_fail_prob,
    #                 'games': n_experiments,
    #                 'wins': wins,
    #                 'losses': results.count('lost'),
    #                 'loops': results.count('loop'),
    #                 'win_rate': 100 * wins / n_experiments,
    #                 'avg_score': np.mean(score),
    #                 'std_score': np.std(score),
    #             })

    # with open(f'results_{version_name}.csv', 'w', newline='') as file:
    #     writer = csv.DictWriter(file, fieldnames=rows[0].keys(), delimiter=';')
    #     writer.writeheader()     # nomes das colunas
    #     writer.writerows(rows)   # uma linha por dicionário
