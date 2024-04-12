import pygame
from player import Player
from opponent import Opponent
from Maps import Map
from BFS_search import BFS_Search
from DFS_search import DFS_Search
from Uniform_cost_search import Uniform_Cost_Search
from pygame.locals import (K_1, K_2, K_3, K_4, K_5, K_6, K_7, K_8, K_9, KEYDOWN, K_0, K_y, K_u, K_i, K_o, K_p, K_h, K_j, K_k, K_l, K_b, K_n, K_m)
from A_Star_search import A_Star_Search
from reflexAgentPlayer import PlayerReflexAgent
from minimax_Search_Agent import MinimaxSearchAgent
from Greedy_search import Greedy_Search

#Initalizes pygame
pygame.init()

#Initalizes all the components that will be used within the game loop
#Colour settings
Pink = (194, 17, 144)
Blue = (0, 166, 255)
Green = (0, 255, 0)
#Initalize the map, player, opponents and agents.
map = Map()
player = Player(map)
opponent1 = Opponent(map)
opponent2 = Opponent(map)
opponent2.rect.center = (345, 405)
playerReflexAgent = PlayerReflexAgent(map)
minimax_agent = MinimaxSearchAgent(map, depth=5)
#Display settings.
current_map = map.small_maze
map.start_point()
Width = 900
Height = 900
Line = 30
screen = pygame.display.set_mode((Width, Height))
#Initalise search algorithms.
BFS_search = BFS_Search()
DFS_search = DFS_Search()
Uniform_cost_search = Uniform_Cost_Search()
A_star_search = A_Star_Search(map)
Greedy_search = Greedy_Search(map)
running = True
#Sets all algorithms and agents to false since they will be activated later.
bfs_search = False
dfs_search = False
bfs_optimal_search = False
dfs_optimal_search = False
uniform_cost_search = False
manhattan_a_star_search = False
euclidean_a_star_search = False
manhattan_a_star_corners_search = False
euclidean_a_star_corners_search = False
manhattan_a_star_search_food = False
euclidean_a_star_search_food = False
manhattan_greedy_search = False
euclidean_greedy_search = False
manhattan_greedy_optimal_search = False
euclidean_greedy_optimal_search = False
minimax_search_agent = False
alpha_beta_pruning_agent = False
expectimax_agent = False
use_player_reflex_agent = False

key_action_map = {
    K_1: 'bfs_search',
    K_2: 'bfs_optimal_search',
    K_3: 'dfs_search',
    K_4: 'dfs_optimal_search',
    K_5: 'euclidean_a_star_search',
    K_6: 'euclidean_a_star_search',
    K_7: 'manhattan_a_star_corners_search',
    K_8: 'euclidean_a_star_corners_search',
    K_9: 'manhattan_a_star_search_food',
    K_0: 'euclidean_a_star_search_food',
    K_y: 'uniform_cost_search',
    K_u: 'manhattan_greedy_search',
    K_i: 'euclidean_greedy_search',
    K_o: 'manhattan_greedy_optimal_search',
    K_p: 'euclidean_greedy_optimal_search',
    K_h: 'minimax_search_agent',
    K_j: 'alpha_beta_pruning_agent',
    K_k: 'expectimax_agent',
    K_l: 'use_player_reflex_agent'
}

#Updates the start and finish points of each algorithm after switching betwen maps.
def update_search_algorithms(map):
    BFS_search.start, BFS_search.finish = map.start_point()
    DFS_search.start, DFS_search.finish = map.start_point()
    Uniform_cost_search.start, Uniform_cost_search.finish = map.start_point()
    A_star_search.start, A_star_search.finish = map.start_point()

#runs the main game loop which allows the visualisation of the maze.
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #Allows the user to be able to press certain buttons which do certain things.
        if event.type == KEYDOWN:
            if event.key in key_action_map:
                # Set the corresponding variable to True
                globals()[key_action_map[event.key]] = True
            #Allows the user to be able to switch between different map sizes.
            #switches to the small map
            elif event.key == K_b:
                current_map = map.small_maze
                map.update_map(current_map)
                player.update_map(map)
                update_search_algorithms(map)
            #switches to the medium map
            elif event.key == K_n:
                current_map = map.medium_maze
                map.update_map(current_map)
                player.update_map(map)
                update_search_algorithms(map)
            #switches to the large map
            elif event.key == K_m:
                current_map = map.large_maze
                map.update_map(current_map)
                player.update_map(map)
                update_search_algorithms(map)
            #Allows the user to be able to activate different search agents within the maze.
            #activates minimax_search_agent
            elif event.key == K_h:
                minimax_search_agent = True
                use_player_reflex_agent = False
                alpha_beta_pruning_agent = False
                expectimax_agent = False
            #activates alpha_beta_pruning_agent
            elif event.key == K_j:
                alpha_beta_pruning_agent = True
                minimax_search_agent = False
                use_player_reflex_agent = False
                expectimax_agent = False
            #activates expectimax_agent
            elif event.key == K_k:
                expectimax_agent = True
                alpha_beta_pruning_agent = False
                minimax_search_agent = False
                use_player_reflex_agent = False
            #activates player_reflex_agent
            elif event.key == K_l:
                use_player_reflex_agent = True
                minimax_search_agent = False
                alpha_beta_pruning_agent = False
                expectimax_agent = False

    #Screen that says "you lose" when you touch an opponent which then resets you back to the start point.
    collision1 = player.rect.colliderect(opponent1.rect)
    collision2 = player.rect.colliderect(opponent2.rect)

    if collision1 or collision2:
        screen.fill((0, 0, 0)) 
        font = pygame.font.Font(None, 64)
        text = font.render('You Lose', True, (255, 255, 255))
        text_rect = text.get_rect(center=(Width / 2, Height /2 ))
        screen.blit(text, text_rect)
        pygame.display.flip()
        pygame.time.delay(1000) 

        # Reset player position
        player.rect.x, player.rect.y = (45, 45)
        map.update_map(map.current_map)

        screen.fill(Pink)

    #Sets the screen background colour.
    screen.fill(Pink)

    #Draws out the maze layout(paths and walls) depending on the map.
    Row = 0
    for line in (current_map): 
        Column = 0
        for char in (line):
            x = Row * (Line)
            y = Column * (Line) 
            if char == '#':
                pygame.draw.rect(screen, Blue, (y, x, Line, Line))
            Column += 1
        Row += 1
    
    #gets the keys pressed by the user.
    key = pygame.key.get_pressed()

    #Draws out the visualisation of the search algorithms for the user to see.
    #Draws out visualisation of bfs_search
    if bfs_search:
        #Initializes the start and finish points of the map.
        map.start_point()
        BFS_search.start = map.start
        BFS_search.finish = map.finish
        #Executes the actual search algorithm for bfs_search
        bfs_path = BFS_search.bfs_Search(map)
        bfs_search = False
        for position in bfs_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(100) #Slows the visualisation of the algorithm
    #Draws out visualisation of the optimal version bfs_search
    elif bfs_optimal_search:
        #Initializes the start and finish points of the map.
        map.start_point()
        BFS_search.start = map.start
        BFS_search.finish = map.finish
        #Executes the actual search algorithm for bfs_optimal_search
        bfs_optimal_path = BFS_search.bfs_Optimal_Search(map)
        bfs_optimal_search = False
        for position in bfs_optimal_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of dfs_search
    elif dfs_search:
        #Initializes the start and finish points of the map.
        map.start_point()
        DFS_search.start = map.start
        DFS_search.finish = map.finish
        #Executes the actual search algorithm for dfs_search
        dfs_path = DFS_search.dfs_Search(map)
        dfs_search = False
        for position in dfs_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(100) #Slows the visualisation of the algorithm
    #Draws out visualisation of the optimal version of dfs_search
    elif dfs_optimal_search:
        #Initializes the start and finish points of the map.
        map.start_point()
        DFS_search.start = map.start
        DFS_search.finish = map.finish
        #Executes the actual search algorithm for the optimal version of dfs_search
        dfs_optimal_path = DFS_search.dfs_Optimal_Search(map)
        dfs_optimal_search = False
        for position in dfs_optimal_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(100) #Slows the visualisation of the algorithm
    #Draws out visualisation of uniform_cost_search
    elif uniform_cost_search:
        #Initializes the start and finish points of the map.
        map.start_point()
        Uniform_cost_search.start = map.start
        Uniform_cost_search.finish = map.finish
        #Executes the actual search algorithm for uniform_cost_search
        uniform_cost_path = Uniform_cost_search.uniform_cost_Search(map)
        uniform_cost_search = False
        for position in uniform_cost_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of manhattan_a_star_search
    elif manhattan_a_star_search:
        #Initializes the start and finish points of the map.
        A_star_search.start = map.start
        A_star_search.finish = map.finish
        #Executes the actual search algorithm for manhattan_a_star_search
        manhattan_path = A_star_search.a_star_Search(A_star_search.manhattan_heuristic_function, map, map.start)
        manhattan_a_star_search = False
        for position in manhattan_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(100) #Slows the visualisation of the algorithm
    #Draws out visualisation of euclidean_a_star_search
    elif euclidean_a_star_search:
        #Initializes the start and finish points of the map.
        A_star_search.start = map.start
        A_star_search.finish = map.finish
        #Executes the actual search algorithm for euclidean_a_star_search
        euclidean_path = A_star_search.a_star_Search(A_star_search.euclidean_heuristic_function, map, map.start)
        euclidean_a_star_search = False
        for position in euclidean_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay() #Slows the visualisation of the algorithm
                #Draws out visualisation of manhattan_a_star_search
    #Draws out visualisation of manhattan_a_star_search_corners
    elif manhattan_a_star_corners_search:
        #Initializes the start and finish points of the map.
        A_star_search.start = map.start
        A_star_search.finish = map.finish
        #Executes the actual search algorithm for manhattan_a_star_sear9ch_corners
        manhattan_corners_path = A_star_search.a_star_search_corners(A_star_search.manhattan_heuristic_function, map, map.start)
        manhattan_a_star_corners_search = False
        for position in manhattan_corners_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of euclidean_a_star_search_corners
    elif euclidean_a_star_corners_search:
        #Initializes the start and finish points of the map.
        A_star_search.start = map.start
        A_star_search.finish = map.finish
        #Executes the actual search algorithm for euclidean_a_star_search_corners
        euclidean_corners_path = A_star_search.a_star_search_corners(A_star_search.euclidean_heuristic_function, map, map.start)
        euclidean_a_star_corners_search = False
        for position in euclidean_corners_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of manhattan_a_star_search_food
    elif manhattan_a_star_search_food:
        #Initializes the start and finish points of the map.
        A_star_search.start = map.start
        A_star_search.finish = map.finish
        #Executes the actual search algorithm for manhattan_a_star_search_food
        manhattan_food_path = A_star_search.a_star_search_food(A_star_search.manhattan_heuristic_function, map)
        manhattan_a_star_search_food = False
        for position in manhattan_food_path:
             #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of euclidean_a_star_search_food
    elif euclidean_a_star_search_food:
        #Initializes the start and finish points of the map.
        A_star_search.start = map.start
        A_star_search.finish = map.finish
        #Executes the actual search algorithm for euclidean_a_star_search_food
        euclidean_food_path = A_star_search.a_star_search_food(A_star_search.euclidean_heuristic_function, map)
        euclidean_a_star_search_food = False
        for position in euclidean_food_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of manhattan_greedy_search
    elif manhattan_greedy_search:
        #Initializes the start and finish points of the map.
        Greedy_search.start = map.start
        Greedy_search.finish = map.finish
        #Executes the actual search algorithm for manhattan_greedy_search
        manhattan_greedy_path = Greedy_search.greedy_search(Greedy_search.manhattan_heuristic_function, map)
        manhattan_greedy_search = False
        for position in manhattan_greedy_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of euclidean_greedy_search
    elif euclidean_greedy_search:
        #Initializes the start and finish points of the map.
        Greedy_search.start = map.start
        Greedy_search.finish = map.finish
        #Executes the actual search algorithm for euclidean_greedy_search
        euclidean_greedy_path =Greedy_search.greedy_search(Greedy_search.euclidean_heuristic_function, map)
        euclidean_greedy_search = False
        for position in euclidean_greedy_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
        #Draws out visualisation of manhattan_greedy_search
    elif manhattan_greedy_optimal_search:
        #Initializes the start and finish points of the map.
        Greedy_search.start = map.start
        Greedy_search.finish = map.finish
        #Executes the actual search algorithm for manhattan_greedy_search
        manhattan_greedy_optimal_path = Greedy_search.greedy_search_optimal(Greedy_search.manhattan_heuristic_function, map)
        manhattan_greedy_optimal_search = False
        for position in manhattan_greedy_optimal_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of euclidean_greedy_search
    elif euclidean_greedy_optimal_search:
        #Initializes the start and finish points of the map.
        Greedy_search.start = map.start
        Greedy_search.finish = map.finish
        #Executes the actual search algorithm for euclidean_greedy_search
        euclidean_greedy_optimal_path = Greedy_search.greedy_search_optimal(Greedy_search.euclidean_heuristic_function, map)
        euclidean_greedy_optimal_search = False
        for position in euclidean_greedy_optimal_path:
            #Calculates centre of the block.
            block_centre_x = (position[0] // Line) * Line + Line // 2
            block_centre_y = (position[1] // Line) * Line + Line // 2
            #displays the path of the algorithm in green.
            screen.fill(Green, player.rect)
            player.rect.center = (block_centre_x, block_centre_y)
            screen.blit(player.surf, player.rect) #Updates the players position visually
            pygame.display.flip() #Refreshes the display
            pygame.time.delay(5) #Slows the visualisation of the algorithm
    #Draws out visualisation of the minimax_search_agent
    elif minimax_search_agent:
        #Get the current positions of the player, opponents and finish tile
        player_pos = (player.rect.x, player.rect.y)
        opponent_pos = (opponent1.rect.x, opponent1.rect.y) or (opponent2.rect.x, opponent2.rect.y)
        finish_pos = map.finish

        #Activate minimax agent to move according to opponent and finish location.
        _, best_move = minimax_agent.minimax(player_pos, opponent_pos, finish_pos, minimax_agent.depth, True)
        #If there is a best position then move the player to it.
        if best_move:
            player.rect.x, player.rect.y = best_move
            pygame.time.delay(100) #Slows the visualisation of the search agent.
    #Draws out visualisation of the alpha_beta_pruning_agent
    elif alpha_beta_pruning_agent:
        #Get the current positions of the player, opponents and finish tile
        player_pos = (player.rect.x, player.rect.y)
        opponent_pos = (opponent1.rect.x, opponent1.rect.y) or (opponent2.rect.x, opponent2.rect.y)
        finish_pos = map.finish

        alpha = float('-inf')
        beta = float('inf')
        #Activate alpha beta pruning agent to move according to opponent and finish location.
        _, best_move = minimax_agent.alpha_beta_pruning(player_pos, opponent_pos, finish_pos, minimax_agent.depth, True, alpha, beta)
        #If there is a best position then move the player to it.
        if best_move:
            player.rect.x, player.rect.y = best_move
            pygame.time.delay(100) #Slows the visualisation of the search agent.
    #Draws out visualisation of the expectimax_agent
    elif expectimax_agent:
        #Get the current positions of the player, opponents and finish tile
        player_pos = (player.rect.x, player.rect.y)
        opponent_pos = (opponent1.rect.x, opponent1.rect.y) or (opponent2.rect.x, opponent2.rect.y)
        finish_pos = map.finish

        #Activate expectimax agent to move according to opponent and finish location.
        _, best_move = minimax_agent.expectimax(player_pos, opponent_pos, finish_pos, minimax_agent.depth, True)
        #If there is a best position then move the player to it.
        if best_move:
            player.rect.x, player.rect.y = best_move
            pygame.time.delay(100) #Slows the visualisation of the search agent.
    #Draws out visualisation of the player_reflex_agent
    elif use_player_reflex_agent:
        #Update position of playerReflexAgent based on the opponents.
        playerReflexAgent.update([opponent1, opponent2])
        #Draw the playerReflexAgent on the screen.
        screen.blit(playerReflexAgent.surf, playerReflexAgent.rect)
        pygame.time.delay(100) #Slows the visualisation of the search agent.
    else:
        #Sets player interaction with opponents.
        player.update(key, opponent1)
        player.update(key, opponent2)
    
    #Sets behaviours for the opponents as well as targets for them.
    opponent1.update_target([player, playerReflexAgent])
    opponent2.update_random(player)

    #Draw out visualisation of opponents and player on screen.
    screen.blit(player.surf, player.rect)
    screen.blit(opponent1.surf, opponent1.rect)
    screen.blit(opponent2.surf, opponent2.rect)
    
    #Refreshes the display
    pygame.display.flip()

#Quits pygame
pygame.quit()
    
    