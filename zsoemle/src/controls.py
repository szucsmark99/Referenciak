import pygame
import sys
from util import write_save

class Controls_Handler():
    def __init__(self, save):
        self.save_file = save
        self.controls = self.save_file["controls"]


    """ def render(self, surface):
        self.draw_text(surface, "Player " + str(self.curr_block+1), 25, pygame.Color((0,0,0)), 390/3, 20)
        self.display_controls(surface, self.save_file["controls"][str(self.curr_block)])
        esc_text = "Press ESC to go back"
        esc_width, esc_height = self.font.size(esc_text)
        esc_x = (surface.get_width() - esc_width) // 2 
        esc_y = surface.get_height() - esc_height - 20  
        self.draw_text(surface, esc_text, 10, pygame.Color((0,0,0)), esc_x, esc_y) """


    def set_new_control(self, current_player, selected_control):
        self.cursor_dict = {}
        i = 0
        for control in self.controls[str(current_player)]: 
                self.cursor_dict[i] = control
                i += 1
        done = False
        while not done:
            for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        if event.key not in self.save_file["controls"][str(current_player)].values():
                            self.save_file["controls"][str(current_player)][selected_control] = event.key
                            write_save(self.save_file)
                            self.selected = False
                            
                            done = True

    def get_controls(self, player_id):
        return self.controls[str(player_id)]
