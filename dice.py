import random
import pygame


class Dice():
    def __init__(self, window, clock) -> None:
        self.window = window
        self.clock = clock

    def drawing_dice(self):
        for i in range(1, 20):
            if i < 16:
                rng = random.randint(1, 6)
                dice = pygame.image.load(f'dice/{rng}.jpg')
                dice_rect = dice.get_rect(center=(480, 570))
                self.window.blit(dice, dice_rect)
                pygame.display.update()
                self.clock.tick(10)
            else:
                dice = pygame.image.load(f'dice/{rng}.jpg')
                dice_rect = dice.get_rect(center=(480, 570))
                self.window.blit(dice, dice_rect)
                self.clock.tick(10)  # all this is for dice rolling animation
        return rng
