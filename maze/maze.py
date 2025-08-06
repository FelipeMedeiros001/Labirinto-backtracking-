# maze.py
import pygame
import numpy as np
import csv
import random
import threading
import time

class Maze:
    '''
    O labirinto é representado por uma matriz binária em arquivo. Onde
    o valor 0 representa um quadrado da parede do labirinto, e o valor 1 representa 
    um quadrado do corredor do labirinto.
    
    O labirinto em memória é representado por uma matriz inteira, indicando para cada
    quadrado se o mesmo é uma parede, um corredor, o prêmio ou o jogador.
    '''
    
    WALL = 0
    HALL = 1
    PLAYER = 2
    PRIZE = 3
    PATH_TAKEN = 4 # Novo estado para caminhos visitados (becos sem saída)
    
    def __init__(self):
        '''
        Inicializa a matriz de inteiros M que representa a lógica do labirinto
        '''
        self.M = None #matriz que representa o labirinto
        pygame.init()

    
    def load_from_csv(self, file_path : str):
        '''
        Função para carregar a matriz de um arquivo CSV 	

        Parameters
        ----------
        file_path : str
            Nome do arquivo contendo a matriz binária que descreve o labirinto.
        '''
        with open(file_path, newline='') as csvfile:
            reader = csv.reader(csvfile)
            self.M = np.array([list(map(int, row)) for row in reader])
            
    def init_player(self):
        '''
        Coloca o prêmio (quadrado amarelo) e o jogador (quadrado azul)
        em posições aleatórias no corredor do labirinto.
        '''
        #escolhendo a posição aleatória do premio em um corredor
        while True:
            posx = random.randint(1, self.M.shape[0]-2)
            posy = random.randint(1, self.M.shape[1]-2)
            if self.M[posx, posy] == Maze.HALL:
                self.M[posx, posy] = Maze.PRIZE
                break

        #escolhendo a posição aleatória do player em um corredor
        while True:
            posx = random.randint(1, self.M.shape[0]-2)
            posy = random.randint(1, self.M.shape[1]-2)
            if self.M[posx, posy] == Maze.HALL:
                self.init_pos_player = (posx, posy)
                break
    
    def find_prize(self, pos : (int, int)) -> bool:
        '''
        Recebe uma posição (x,y) do tabuleiro e indica se o prêmio está contido
        naquela posição.
        '''
        if self.M[pos[0], pos[1]] == Maze.PRIZE:
            return True
        else:
            return False
        
    def is_free(self, pos : (int, int)) -> bool:
        '''
        Indica se a posição fornecida está livre para o jogador acessar, ou seja, 
        se for corredor ou prêmio.
        '''
        # Verifica se está dentro dos limites da matriz
        if 0 <= pos[0] < self.M.shape[0] and 0 <= pos[1] < self.M.shape[1]:
            # Retorna True se for um corredor (HALL) ou o prêmio (PRIZE)
            if self.M[pos[0], pos[1]] in [Maze.HALL, Maze.PRIZE]:
                return True
        return False
        
    def mov_player(self, pos : (int, int)) -> None:
        '''
        Move o jogador para uma nova posição do labirinto desde que ela seja uma
        posição corredor na matriz M.
        '''
        if self.M[pos[0], pos[1]] == Maze.HALL:
            self.M[pos[0], pos[1]] = Maze.PLAYER
    
    def get_init_pos_player(self) -> (int, int):
        '''
        Indica a posição inicial do jogador dentro do labirinto que foi gerada 
        de forma aleatória.
        '''
        return self.init_pos_player
            
    def run(self):
        '''
        Thread responsável pela atualização da visualização do labirinto.
        '''
        th = threading.Thread(target=self._display)
        th.daemon = True # Permite que o programa feche mesmo se a thread estiver rodando
        th.start()
    
    def _display(self, cell_size=15):
        '''
        Método privado para exibir o labirinto na tela mapeando os valores lógicos
        atribuídos em cada casa da matriz M, seguindo as constantes definidas na classe.
        '''
        rows, cols = self.M.shape
        width, height = cols * cell_size, rows * cell_size
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Labirinto - Solução com Backtracking")
    
        # Cores
        BLACK = (0, 0, 0)         # Parede
        GRAY = (192, 192, 192)    # Corredor
        BLUE = (0, 0, 255)        # Caminho da solução
        GOLD = (255, 215, 0)      # Prêmio
        DARK_GRAY = (80, 80, 80)  # Caminho explorado (beco sem saída)
    
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            
            if not running:
                break

            screen.fill(BLACK)
    
            # Desenhar o labirinto
            for y in range(rows):
                for x in range(cols):
                    color = BLACK # Padrão
                    cell_value = self.M[y, x]
                    if cell_value == Maze.WALL:
                        color = BLACK
                    elif cell_value == Maze.HALL:
                        color = GRAY
                    elif cell_value == Maze.PLAYER:
                        color = BLUE
                    elif cell_value == Maze.PRIZE:
                        color = GOLD
                    elif cell_value == Maze.PATH_TAKEN: 
                        color = DARK_GRAY
                        
                    pygame.draw.rect(screen, color, (x * cell_size, y * cell_size, cell_size, cell_size))
    
            pygame.display.flip()
            time.sleep(0.01) 
        
        pygame.quit()