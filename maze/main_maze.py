# main_maze.py
# -*- coding: utf-8 -*-
import time
from maze import Maze
from collections import deque

#CONFIGURAÇÃO INICIAL DO LABIRINTO 
maze_csv_path = "labirinto1.txt"  # Garanta que este arquivo esteja na mesma pasta
maze = Maze()
maze.load_from_csv(maze_csv_path)
maze.init_player()
maze.run() # Inicia a visualização em uma thread separada

# Aguarda um momento para a janela do Pygame iniciar
time.sleep(1) 


# 1. Crie uma nova pilha
stack = deque()

# 2. Localize a posição inicial do jogador
start_pos = maze.get_init_pos_player()

# 3. Insira a localização inicial na pilha
stack.append(start_pos)
maze.mov_player(start_pos) # Marca a posição inicial como parte do caminho

found = False
print("Iniciando busca pelo tesouro...")

# 4. Enquanto a pilha não estiver vazia
while stack:
    # Espia a posição atual (último item da pilha) sem removê-la
    current_pos = stack[-1]

    # Para a visualização ficar mais clara, adiciona uma pequena pausa
    time.sleep(0.02)

    # 5. Se a posição tiver o prêmio no local, o caminho foi encontrado
    if maze.find_prize(current_pos):
        print("Tesouro encontrado na posição:", current_pos)
        found = True
        break

    # 6. Caso contrário vê as casas adjacentes 
    (r, c) = current_pos
    neighbors = [(r-1, c), (r, c+1), (r+1, c), (r, c-1)]
    
    moved_to_neighbor = False
    for next_pos in neighbors:
        # Se a casa adjacente estiver livre (for corredor ou prêmio)...
        if maze.is_free(next_pos):
            # Mova o jogador para este local
            maze.mov_player(next_pos)
            # Insira a nova posição na pilha
            stack.append(next_pos)
            moved_to_neighbor = True
            break # Para de procurar vizinhos e continua o loop while com a nova posição

    # Se não houver vizinhos livres (beco sem saída)
    if not moved_to_neighbor:
        # Retire a localização da pilha (backtrack)
        dead_end_pos = stack.pop()
        # Marca a posição como um caminho explorado sem saída
        maze.M[dead_end_pos[0], dead_end_pos[1]] = maze.PATH_TAKEN



if not found:
    print("Não foi possível encontrar o tesouro. Todos os caminhos foram explorados.")

# Mantém a janela aberta por 15 segundos para visualização do resultado final
print("A janela fechará em 15 segundos.")
time.sleep(15)