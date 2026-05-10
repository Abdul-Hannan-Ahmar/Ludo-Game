import pygame

class Button:
    def __init__(self, x, y, image, w, h):
        # self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale))) # this line is used when images are of same size
        self.image = pygame.transform.scale(image, (w, h))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.clicked = False
    def draw_dice(self, sc):

        action = False

        # get mouse position
        pos = pygame.mouse.get_pos()
        
        # check the mouse over the button
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] and self.clicked == False:
                self.clicked = True
                action = True
        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False

        sc.blit(self.image, (self.rect.x, self.rect.y))

        return action        

