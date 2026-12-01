import pygame

import config

class ImageButton():
    def __init__(self, x, y, image, scale, active, surface):
        width = image.get_width()
        height = image.get_height()
        self.active = active
        self.surface = surface
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.clicked = False
    
    def draw(self, surface):
        action = False

        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        

        surface.blit(self.image, (self.rect.x, self.rect.y))

        if self.rect.collidepoint(mouse_pos) and not self.active:
            pygame.draw.rect(surface, config.BUTTON_BORDER_COLOR, self.rect, 5)
        elif self.active:
            pygame.draw.rect(surface, config.BUTTON_SELECTED_BORDER_COLOR, self.rect, 5)
        # Rajzolj egy fekete téglalapot a kép köré
        
        return action

class TextButton():
    def __init__(self, text, x, y, width, height, surface, active = False, size = 20, custom_hover = None, check_click=True):
        self.text = text
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.active = active
        self.size = size
        self.surface = surface
        self.clicked = False
        self.custom_hover = custom_hover
        self.check_click = check_click
    
    def draw(self):
        font = pygame.font.Font('freesansbold.ttf', self.size)


        button_text = font.render(self.text, True, config.BUTTON_FONT_COLOR)
        button_rect = pygame.rect.Rect((self.x, self.y), (self.width, self.height))

        mouse_pos = pygame.mouse.get_pos()
        if button_rect.collidepoint(mouse_pos) and not self.active and self.custom_hover is None:
            button_text = font.render(self.text, True, config.BUTTON_HOVER_FONT_COLOR)
            pygame.draw.rect(self.surface, config.BUTTON_HOVER_BACKGROUND_COLOR, button_rect, 0, 0)
            pygame.draw.rect(self.surface, config.BUTTON_HOVER_BORDER_COLOR, button_rect, 3, 0)
        elif not self.active and self.custom_hover is not None and self.custom_hover:
            button_text = font.render(self.text, True, config.BUTTON_HOVER_FONT_COLOR)
            pygame.draw.rect(self.surface, config.BUTTON_HOVER_BACKGROUND_COLOR, button_rect, 0, 0)
            pygame.draw.rect(self.surface, config.BUTTON_HOVER_BORDER_COLOR, button_rect, 3, 0)
        elif self.active:
            pygame.draw.rect(self.surface, config.BUTTON_BACKGROUND_COLOR, button_rect, 0, 0)
            pygame.draw.rect(self.surface, config.BUTTON_SELECTED_BORDER_COLOR, button_rect, 3, 0)
        else:
            pygame.draw.rect(self.surface, config.BUTTON_BACKGROUND_COLOR, button_rect, 0, 0)
            pygame.draw.rect(self.surface, config.BUTTON_BORDER_COLOR, button_rect, 3, 0)
        

        center = button_rect.center
        text_x =  center[0] - int(button_text.get_width() / 2)
        text_y = center[1] - int(button_text.get_height() / 2)

        if not self.check_click:
            self.surface.blit(button_text, (text_x, text_y))
            return

        action = False
        
        if button_rect.collidepoint(mouse_pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                action = True
        
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        self.surface.blit(button_text, (text_x, text_y))

        return action
