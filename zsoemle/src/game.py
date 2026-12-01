import pygame;
import config;
from random import randint
import time

import os
import json
from save import Save
from datetime import datetime

from menu import MainMenu, NewGameMenu, LoadGameMenu, OptionsMenu;
from button import ImageButton, TextButton
from blocks.blocks import Wall, Box, Road
from player import Player
from enemy import Enemy
from bomb import Bomb
from power_up import FireUp, BombPlus, SpeedDown, FireDown, NoBomb, AutoPlant
from explosion import Explosion

class Game:
    
    map_data = [[6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
                    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
                    [6,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,6],
                    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
                    [6,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,6],
                    [6,0,0,0,0,0,0,4,0,0,0,0,0,0,0,0,6],
                    [6,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,6],
                    [6,0,0,0,0,0,0,6,0,0,0,0,0,0,0,0,6],
                    [6,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,6],
                    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
                    [6,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,6],
                    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
                    [6,0,4,0,4,0,4,0,4,0,4,0,4,0,4,0,6],
                    [6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6],
                    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6]]
    
    def __init__(self):
        pygame.init()
        self.running, self.playing = True, False
        self.UP_KEY, self.DOWN_KEY, self.START_KEY, self.BACK_KEY, self.LEFT_KEY, self.RIGHT_KEY, self.PLANT_BOMB = False, False, False, False, False, False, False
        self.display = pygame.Surface(config.WINDOW_SIZE)
        self.window = pygame.display.set_mode(config.WINDOW_SIZE)
        self.font_name = pygame.font.get_default_font()
        self.new_click = True
        self.main_menu = MainMenu(self)
        self.new_game = NewGameMenu(self)
        self.load_game = LoadGameMenu(self)
        self.options = OptionsMenu(self)
        self.current_menu = self.main_menu
        self.map = None
        self.map_surface= None
        self.block_size = config.SIZE
        self.players = []
        self.enemies = []
        self.bombs = []
        self.power_ups = []
        self.explosions = []
        self.player_board_surface = None
        self.save_clicked = False
        self.exit_clicked = False
        self.exit_btn_coords = None
        self.exit_btn_size = None
        self.start_btn_coords = None
        self.start_button_size = None
        self.clock = pygame.time.Clock()
        self.move_timer = 0
        self.enemy_move_timer = 0
        self.enemy_move_delay = 200
        self.player_move_delay = 100

    def game_loop(self):
        self.generate_map("asd")
        self.game_init()

        count = 0 # temporary testing
        for player in self.players:
            player.update_controls()
        
        while self.playing:
            self.check_events()
            self.clock.tick(config.FPS)
            self.move_timer += self.clock.get_time()
            self.enemy_move_timer += self.clock.get_time()
            
            if self.move_timer >= self.player_move_delay:
                for player in self.players:
                    temp = player.direction 
                    movement = False 

                    if not player.moving_up and not player.moving_down and not player.moving_left and not player.moving_right:
                        player.frame = 0
                    
                    if player.moving_up:
                        temp = 0
                        player.move(self.map, 0, -1, self.enemies)
                        movement = True
                    elif player.moving_down:
                        temp = 2
                        player.move(self.map, 0, 1, self.enemies)
                        movement = True
                    elif player.moving_left:
                        temp = 3
                        player.move(self.map, -1, 0, self.enemies)
                        movement = True
                    elif player.moving_right:
                        temp = 1
                        player.move(self.map, 1, 0, self.enemies)
                        movement = True

                    if temp != player.direction:
                        player.frame = 0
                        player.direction = temp

                    if movement:
                        if player.frame == 2:
                            player.frame = 0
                        else:
                            player.frame += 1
                self.move_timer = 0
            
            
            if self.START_KEY or self.exit_clicked:
                self.playing = False
            
            if count == 20: # temporary testing
                # self.bombs.append(Bomb(7,7,config.BOMB_DEFAULT_RANGE, self.players[0]))
                self.power_ups.append(FireUp(11, 11))
                self.power_ups.append(AutoPlant(5, 3))



            if self.enemy_move_timer >= self.enemy_move_delay:
                for enemy in self.enemies:
                    enemy.move(self.map, self.players) 
                self.enemy_move_timer = 0  
            
            self.draw_map()
            self.draw_players()
            self.draw_enemies()
            self.draw_bombs()
            self.draw_power_ups()
            self.draw_explosions()
            
            self.draw_player_board()
            self.window.blit(self.map_surface, (0, 0))
            self.window.blit(self.player_board_surface, (0, config.SIZE * 15))
            pygame.display.update()
            self.reset_keys()
            count += 1 # temporary testing
            
            self.check_click()


    def game_init(self, path=None, scale=None): # I don't know what are the last two parameters
        self.init_players()
        self.init_enemies()
        self.power_ups = []
        self.explosions = []

    def generate_map(self, map_name):
        blocks = []
        # temporary for testing
        
        x,y = 0, 0
        for row in self.map_data:
            x = 0
            map_row = []
            for block in row:
                if block == 0:
                    map_row.append(Road(x, y))
                elif block == 4:
                    map_row.append(Box(x, y))
                elif block == 6:
                    map_row.append(Wall(x, y))
                else:
                    print("error: ", block)
                x += 1
            blocks.append(map_row)
            y += 1

        self.map_w, self.map_h = x * self.block_size, y * self.block_size
        self.map_surface = pygame.Surface((self.map_w, self.map_h))
        self.map = blocks

    def draw_map(self):
        self.display.fill(config.BLACK_ALPHA_COLOR)
        for row in self.map:
            for block in row:
                block.draw(self.map_surface)
        

    def init_players(self):
        self.players = []
        for i in range(self.new_game.players):
            i += 1
            if i == 1:
                player_x = config.PLAYER_ONE_DEFAULT_X_POSITION
                player_y = config.PLAYER_ONE_DEFAULT_Y_POSITION
                direction = config.PLAYER_ONE_DEFAULT_DIRECTION

                frame = config.PLAYER_ONE_DEFAULT_FRAME
                animation = config.PLAYER_ONE_DEFAULT_ANIMATION

                self.players.append(Player(player_x, player_y, direction, frame, i))
            elif i == 2:
                player_x = config.PLAYER_TWO_DEFAULT_X_POSITION
                player_y = config.PLAYER_TWO_DEFAULT_Y_POSITION
                direction = config.PLAYER_TWO_DEFAULT_DIRECTION

                frame = config.PLAYER_ONE_DEFAULT_FRAME
                animation = config.PLAYER_ONE_DEFAULT_ANIMATION

                self.players.append(Player(player_x, player_y, direction, frame, i))
            elif i == 3:
                player_x = config.PLAYER_THREE_DEFAULT_X_POSITION
                player_y = config.PLAYER_THREE_DEFAULT_Y_POSITION
                direction = config.PLAYER_THREE_DEFAULT_DIRECTION

                frame = config.PLAYER_ONE_DEFAULT_FRAME
                animation = config.PLAYER_ONE_DEFAULT_ANIMATION

                self.players.append(Player(player_x, player_y, direction, frame, i))

    def draw_players(self):
        for player in self.players:
            player.draw(self.map_surface)

    def draw_player_board(self):
        self.player_board_surface = pygame.Surface((self.map_w, config.SIZE * 2))
        self.player_board_surface.fill(config.BUTTON_HOVER_BACKGROUND_COLOR)

        player_count = len(self.players)
        first_x_coordinate = int(config.WINDOW_WIDTH / (player_count + 1) / 2)
        for i in range(player_count):
            label = ""
            if i == 0:
                label = "Player 1: " + str(self.players[i].points)
            elif i == 1:
                label = "Player 2: " + str(self.players[i].points)
            elif i == 2:
                label = "Player 3: " + str(self.players[i].points)
            else:
                print("draw_player_board() error")

            if i == 0:
                self.draw_text(label, 20, first_x_coordinate, config.SIZE, self.player_board_surface, config.BACKGROUND_COLOR)
            elif i == 1:
                self.draw_text(label, 20, first_x_coordinate * 3, config.SIZE, self.player_board_surface, config.BACKGROUND_COLOR)
            elif i == 2:
                self.draw_text(label, 20, first_x_coordinate * 5, config.SIZE, self.player_board_surface, config.BACKGROUND_COLOR)
            
        self.exit_btn_size = (70, 30)
        self.exit_btn_coords = (config.WINDOW_WIDTH - self.exit_btn_size[0] - 10, config.SIZE * 16)
        exit_btn_rect = pygame.rect.Rect(self.exit_btn_coords, self.exit_btn_size)
        is_cursor_on_exit_button = exit_btn_rect.collidepoint(pygame.mouse.get_pos())
        
        if pygame.mouse.get_pressed()[0] and is_cursor_on_exit_button and self.new_click:
            self.playing = False


        self.draw_text_button(
            "Exit", 
            self.exit_btn_coords[0], 
            config.SIZE, 
            self.exit_btn_size[0], 
            self.exit_btn_size[1], 
            self.player_board_surface, 
            size = 15, 
            custom_hover = is_cursor_on_exit_button,
            check_click = False )
        
        self.save_btn_size = (70, 30)
        self.save_btn_coords = (config.WINDOW_WIDTH - (self.save_btn_size[0] * 2) - 20, config.SIZE * 16)
        save_btn_rect = pygame.rect.Rect(self.save_btn_coords, self.save_btn_size)
        is_cursor_on_save_button = save_btn_rect.collidepoint(pygame.mouse.get_pos())
        
        
        if pygame.mouse.get_pressed()[0] and self.new_click:
            self.new_save_game()

        self.draw_text_button(
            "Save", 
            self.save_btn_coords[0], 
            config.SIZE, 
            self.save_btn_size[0], 
            self.save_btn_size[1], 
            self.player_board_surface, 
            size = 15, 
            custom_hover = is_cursor_on_save_button,
            check_click = False )
        
    def init_enemies(self): # must be called after init_players
        self.enemies = []
        while len(self.enemies) is not config.ENEMY_COUNT:
            enemy_x = randint(1, config.MAP_WIDTH - 2)
            enemy_y = randint(1, config.MAP_HEIGHT - 1)
            can_be_placed = True

            for player in self.players:
                if not self.enemy_can_be_placed(enemy_x, enemy_y, player.x, player.y):
                    can_be_placed = False
                    break
            
            if can_be_placed:
                self.enemies.append(Enemy(enemy_x, enemy_y))

    def enemy_can_be_placed(self, enemy_x, enemy_y, player_x, player_y):
        if enemy_y is player_y and enemy_x is player_x:
            return False
        
        if abs(player_x - enemy_x) < config.ENEMY_DISTANCE_FROM_PLAYER and abs(player_y - enemy_y) < config.ENEMY_DISTANCE_FROM_PLAYER:
            return False
        
        if not self.map[enemy_y][enemy_x].is_walkable:
            return False

        return True

    def draw_enemies(self):
        for enemy in self.enemies:
            enemy.draw(self.map_surface)

    def draw_bombs(self):
        for bomb in reversed(self.bombs): # reversed because we can delete easily from the bombs while iterating through it
            if bomb.update():
                self.explosions.append(
                    Explosion(
                        bomb.x,
                        bomb.y, 
                        self.map, 
                        self.power_ups,
                        self.bombs,
                        self.explosions,
                        self.players,
                        self.enemies,
                        bomb.owner,
                        bomb.range
                        )
                )
                for player in self.players:
                    player.check_death(self.explosions)
                self.bombs.remove(bomb)

            bomb.draw(self.map_surface)

    def draw_explosions(self):
        for explosion in reversed(self.explosions):
            explosion.bomb_chain(self.map_surface)

            if explosion.explosion_ended:
                self.explosions.remove(explosion)
                explosion.bomb_owner.planted_bombs -= 1

    def draw_power_ups(self):
        for power_up in self.power_ups:
            power_up.draw(self.map_surface)

    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running, self.playing = False, False
                self.current_menu.run_display = False 
                
            elif event.type == pygame.KEYDOWN:
                # Billentyű lenyomása esetén beállítjuk az irányítás állapotát
                for player in self.players:
                    if event.key == player.controls['Up']:
                        player.moving_up = True
                    elif event.key == player.controls['Down']:
                        player.moving_down = True
                    elif event.key == player.controls['Left']:
                        player.moving_left = True
                    elif event.key == player.controls['Right']:
                        player.moving_right = True
                    elif event.key == player.controls['Plant Bomb']:
                        player.plant_bomb(self.bombs)
            
            elif event.type == pygame.KEYUP:
                # Billentyű felengedése esetén visszaállítjuk az irányítás állapotát
                for player in self.players:
                    if event.key == player.controls['Up']:
                        player.moving_up = False
                    elif event.key == player.controls['Down']:
                        player.moving_down = False
                    elif event.key == player.controls['Left']:
                        player.moving_left = False
                    elif event.key == player.controls['Right']:
                        player.moving_right = False


                    

    def reset_keys(self):
        self.UP_KEY, self.DOWN_KEY, self.START_KEY, self.BACK_KEY, self.LEFT_KEY, self.RIGHT_KEY = False, False, False, False, False, False

    def draw_text(self, text, size, x, y, surface, color=config.BUTTON_FONT_COLOR):
        font = pygame.font.Font(self.font_name, size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.center = (x, y)
        surface.blit(text_surface, text_rect)

    def draw_image_button(self, x, y, img_url, scale, active) -> bool:
        image = pygame.image.load(img_url).convert_alpha()
        btn = ImageButton(x, y, image, scale, active, self.display)

        return btn.draw(self.display)
    
    def draw_text_button(self, text, x, y, width, height, surface, active = False, size=20, custom_hover=None, check_click=True) -> bool:
        btn = TextButton(text, x, y, width, height, surface, active, size, custom_hover, check_click)
        
        return btn.draw()
    
    def check_click(self):
        if pygame.mouse.get_pressed()[0] and self.new_click:
            self.new_click = False
        elif not self.new_click and not pygame.mouse.get_pressed()[0]:  
            self.new_click = True

    
    # Save Game
    def new_save_game(self):
        data = Save.get_from_file('save-games.json');
        if (len(data) <= 0):
            self.save_game(0);
        elif (len(data) >= config.MAX_SAVE_GAME):
            min_index = 0;
            for i in range(config.MAX_SAVE_GAME):
                if (data[str(min_index)]['time'] > data[str(i)]['time']):
                    min_index = i;
            self.save_game(min_index);
            return
        else:
            for i in range(config.MAX_SAVE_GAME):
                if (not str(i) in data):
                    self.save_game(i);
                    return

    def save_game(self, file_index):
        data = Save.get_from_file('save-games.json');
        data[str(file_index)] = {
            "title": str(datetime.today().date()),
            "file": f'save-game-{file_index}.json',
            'time': int(time.time())
        }
        Save.put_to_file('save-games.json', data)

        config = {
            'x': 0,
            'y': 0
        }
        blocks = []
        players = []
        enemies = []
        bombs = []
        power_ups = []
        explosions = []

        if (len(self.map) > 0):
            for y in range(len(self.map)):
                config['y'] = y
                for x in range(len(self.map[y])):
                    config['x'] = x
                    block_type = self.map[y][x].get_type()

                    if (block_type == 'box' or block_type == 'wall'):
                        blocks.append({
                            'type': block_type,
                            'x': x,
                            'y': y
                        })
        
        if (len(self.bombs) > 0):
            for bomb in self.bombs:
                bombs.append({
                    'x': bomb.x,
                    'y': bomb.y,
                    'range': bomb.range,
                    'frame': bomb.frame,
                    'owner': bomb.owner.player_id,
                    'elapsed_time': bomb.elapsed_time
                })

        if (len(self.power_ups) > 0):
            print('@Todo: Save power_ups')
            
        if (len(self.explosions) > 0):
            print('@Todo: Save explosions')

        for player in self.players:
            players.append({
                'id': player.player_id,
                'x': player.x,
                'y': player.y,
                'direction': player.direction,
                'points': player.points,
                'frame': player.frame
            })

        for enemy in self.enemies:
            enemies.append({
                'x': enemy.x,
                'y': enemy.y
            })

        Save.put_to_file(f'save-game-{file_index}.json', {
            'config': config,
            'players': players,
            'enemies': enemies,
            'bombs': bombs,
            'blocks': blocks,
            'power_ups': power_ups,
            'explosions': explosions
        });