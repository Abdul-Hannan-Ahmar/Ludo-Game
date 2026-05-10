import pygame
from sys import exit
import sys
import time
import subprocess

import button
import locate
import dice
import indices
import simple_pawn_blitting

pygame.init()

# selecting the number of the players
window = pygame.display.set_mode((540, 600))
pygame.display.set_caption("LUDO GAME")
im = pygame.image.load('images/board.jpg').convert_alpha()
im = pygame.transform.scale(im, (540, 600))
im.set_alpha(110)
rvy = pygame.image.load('images/2p.png')
rvy = pygame.transform.scale(rvy, (406, 120))
rvyvb = pygame.image.load('images/3p.png')
rvyvb = pygame.transform.scale(rvyvb, (406, 120))
rvyvbvg = pygame.image.load('images/4p.png')
rvyvbvg = pygame.transform.scale(rvyvbvg, (406, 120))
rvy_rect = rvy.get_rect()
rvyvb_rect = rvyvb.get_rect()
rvyvbvg_rect = rvyvbvg.get_rect()
rvy_rect.center = (275, 150)
rvyvb_rect.center = (280, 300)
rvyvbvg_rect.center = (280, 460)
clock = pygame.time.Clock()
count = 1
t_player = 0
running = True
while running:
    window.fill((0, 0, 0))
    frame = pygame.image.load(f'images/{count}.png').convert_alpha()
    frame.set_alpha(130)
    frame = pygame.transform.scale(frame, (540, 600))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if rvy_rect.collidepoint(mouse_pos):
                t_player = 2
                entered = True
                running = False

            elif rvyvb_rect.collidepoint(mouse_pos):
                t_player = 3
                entered = True
                running = False
            elif rvyvbvg_rect.collidepoint(mouse_pos):
                t_player = 4
                entered = True
                running = False
    window.blit(im, (0, 0))
    pygame.draw.rect(window, (0, 0, 0), (72, 77, 396, 446), 5)
    pygame.draw.line(window, (0, 0, 0), (72, 220), (465, 220), 5)
    pygame.draw.line(window, (0, 0, 0), (72, 370), (465, 370), 5)

    window.blit(frame, (0, 0))
    window.blit(rvy, rvy_rect)
    window.blit(rvyvb, rvyvb_rect)
    window.blit(rvyvbvg, rvyvbvg_rect)
    count += 1
    pygame.display.update()
    if count > 4:
        count = 1
    clock.tick(5)


# a functoin for restarting the game
def restart_game():
    python = sys.executable
    subprocess.call([python] + sys.argv)


# getting all the indices of all the pawns to be utilized later
initial_pos_r = indices.indice_list(-3)
initial_pos_b = indices.indice_list(-2)
initial_pos_y = indices.indice_list(-1)
initial_pos_g = indices.indice_list(0)
list_r_1 = indices.indice_list(1)
list_r_2 = indices.indice_list(2)
list_r_3 = indices.indice_list(3)
list_r_4 = indices.indice_list(4)
list_b_1 = indices.indice_list(5)
list_b_2 = indices.indice_list(6)
list_b_3 = indices.indice_list(7)
list_b_4 = indices.indice_list(8)
list_y_1 = indices.indice_list(9)
list_y_2 = indices.indice_list(10)
list_y_3 = indices.indice_list(11)
list_y_4 = indices.indice_list(12)
list_g_1 = indices.indice_list(13)
list_g_2 = indices.indice_list(14)
list_g_3 = indices.indice_list(15)
list_g_4 = indices.indice_list(16)

# loading board image as well as defining window
window = pygame.display.set_mode((540, 600))
window.fill((250, 250, 250))
pygame.draw.rect(window, "black", (0, 540, 540, 4))
board = pygame.image.load('images/board.jpg')
pygame.display.set_caption("LUDO GAME")
clock = pygame.time.Clock()

# loading all pawn images
piece = pygame.image.load('images/r pawn.png').convert_alpha()
piece_r = pygame.transform.scale(piece, (25, 32))
piece = pygame.image.load('images/b pawn.png').convert_alpha()
piece_b = pygame.transform.scale(piece, (25, 32))
piece = pygame.image.load('images/y pawn.png').convert_alpha()
piece_y = pygame.transform.scale(piece, (25, 32))
piece = pygame.image.load('images/g pawn.png').convert_alpha()
piece_g = pygame.transform.scale(piece, (25, 32))

# now creating instances of all the pawns using locaton class
# for red
piece_r_1 = locate.Location(-1, initial_pos_r[0], True, list_r_1)
piece_r_2 = locate.Location(-1, initial_pos_r[1], True, list_r_2)
piece_r_3 = locate.Location(-1, initial_pos_r[2], True, list_r_3)
piece_r_4 = locate.Location(-1, initial_pos_r[3], True, list_r_4)
# for blue
piece_b_1 = locate.Location(-1, initial_pos_b[0], True, list_b_1)
piece_b_2 = locate.Location(-1, initial_pos_b[1], True, list_b_2)
piece_b_3 = locate.Location(-1, initial_pos_b[2], True, list_b_3)
piece_b_4 = locate.Location(-1, initial_pos_b[3], True, list_b_4)
# for yellow
piece_y_1 = locate.Location(-1, initial_pos_y[0], True, list_y_1)
piece_y_2 = locate.Location(-1, initial_pos_y[1], True, list_y_2)
piece_y_3 = locate.Location(-1, initial_pos_y[2], True, list_y_3)
piece_y_4 = locate.Location(-1, initial_pos_y[3], True, list_y_4)
# for green
piece_g_1 = locate.Location(-1, initial_pos_g[0], True, list_g_1)
piece_g_2 = locate.Location(-1, initial_pos_g[1], True, list_g_2)
piece_g_3 = locate.Location(-1, initial_pos_g[2], True, list_g_3)
piece_g_4 = locate.Location(-1, initial_pos_g[3], True, list_g_4)

# loading image to be used for clicking in order to roll dice
image_to_be_clicked = pygame.image.load('dice/1.jpg')
img_to_be_clicked = button.Button(480, 570, image_to_be_clicked, 40, 40)

# calling dice class of dice module to create an instance
dice = dice.Dice(window, clock)

# creating instance of buttons to be utilized when the game is being paused
quit_image = pygame.image.load("images/Quit Button.JPG")
restart_image = pygame.image.load("images/Restart Button.JPG")
quit_button = button.Button(60, 570, quit_image, 60, 40)
restart_button = button.Button(200, 570, restart_image, 80, 40)

# loading the image to be displayed for the winner
won_img = pygame.image.load("images/Won img.jpg")
won_img = pygame.transform.scale(won_img, (216, 216))
won_rect = won_img.get_rect()

# defining the required variables
player_track = 0
track = 0
running = True
flag_for_dice = False
clashed = []
game_paused = False

# defining lists for keeping the record of of all free pawns that are eligible to to move
r_free_pawns = []
b_free_pawns = []
y_free_pawns = []
g_free_pawns = []

# for which are just at initial positions
r_pawns = [piece_r_1, piece_r_2, piece_r_3, piece_r_4]
b_pawns = [piece_b_1, piece_b_2, piece_b_3, piece_b_4]
y_pawns = [piece_y_1, piece_y_2, piece_y_3, piece_y_4]
g_pawns = [piece_g_1, piece_g_2, piece_g_3, piece_g_4]

# THE START OF MAIN LOOP  OF THE GAME
while running:
    track += 1

    # first of all displaying the board image and handling for quit
    for event in pygame.event.get():
        if event.type == pygame.QUIT or quit_button.draw_dice(window):
            running = False
    window.blit(board, (0, 0))
    if restart_button.draw_dice(window):
        pygame.quit()
        restart_game()
    # chek for the dice when it can be clicked and rolling of dice
    if img_to_be_clicked.draw_dice(window):
        if track > 0:
            if not flag_for_dice:
                # try to not remove pawns when clicked button
                simple_pawn_blitting.red_pawns(window, piece_r, piece_r_1, piece_r_2, piece_r_3, piece_r_4)
                if t_player == 3 or t_player == 4:
                    simple_pawn_blitting.blue_pawns(window, piece_b, piece_b_1, piece_b_2, piece_b_3, piece_b_4)
                simple_pawn_blitting.yellow_pawns(window, piece_y, piece_y_1, piece_y_2, piece_y_3, piece_y_4)
                if t_player == 4:
                    simple_pawn_blitting.green_pawns(window, piece_g, piece_g_1, piece_g_2, piece_g_3, piece_g_4)
                # call for dice
                d_no = dice.drawing_dice()
                rng = d_no
                flag_for_dice = True
                time.sleep(0.8)

    # deciding the player
    if player_track % 4 == 0:
        player = "r"
        pygame.draw.rect(window, 0xeb151f, (340, 550, 40, 40))
    elif player_track % 4 == 1:
        if t_player == 2:
            player_track += 1
        player = "b"
        pygame.draw.rect(window, 0x1295e7, (340, 550, 40, 40))
    elif player_track % 4 == 2:
        player = "y"
        pygame.draw.rect(window, 0xffde15, (340, 550, 40, 40))
    elif player_track % 4 == 3:
        if t_player == 3 or t_player == 2:
            player_track += 1
        player = "g"
        pygame.draw.rect(window, 0x049645, (340, 550, 40, 40))

    # setting the flag false again if there is no pawn in free pawns and switching to the next player
    if flag_for_dice:
        if rng != 6:
            if player == "r" and len(r_free_pawns) == 0:
                flag_for_dice = False
                player_track += 1
            elif player == "b" and len(b_free_pawns) == 0:
                flag_for_dice = False
                player_track += 1
            elif player == "y" and len(y_free_pawns) == 0:
                flag_for_dice = False
                player_track += 1
            elif player == "g" and len(g_free_pawns) == 0:
                flag_for_dice = False
                player_track += 1

    # setting up a code for player switching if there is no possible pawn that can get move
    if player == "r":
        if flag_for_dice:
            if len(r_free_pawns) != 0 and rng != 6:
                flag_for_dice = False
                player_track += 1
                for i in r_free_pawns:
                    if len(list_r_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break
            elif len(r_pawns) == 0 and len(r_free_pawns) != 0 and rng == 6:
                flag_for_dice = False
                player_track += 1
                for i in r_free_pawns:
                    if len(list_r_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break

    if player == "b":
        if flag_for_dice:
            if len(b_free_pawns) != 0 and rng != 6:
                flag_for_dice = False
                player_track += 1
                for i in b_free_pawns:
                    if len(list_b_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break
            elif len(b_pawns) == 0 and len(b_free_pawns) != 0 and rng == 6:
                flag_for_dice = False
                player_track += 1
                for i in r_free_pawns:
                    if len(list_b_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break

    if player == "y":
        if flag_for_dice:
            if len(y_free_pawns) != 0 and rng != 6:
                flag_for_dice = False
                player_track += 1
                for i in y_free_pawns:
                    if len(list_y_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break
            elif len(y_pawns) == 0 and len(y_free_pawns) != 0 and rng == 6:
                flag_for_dice = False
                player_track += 1
                for i in y_free_pawns:
                    if len(list_y_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break

    if player == "g":
        if flag_for_dice:
            if len(g_free_pawns) != 0 and rng != 6:
                flag_for_dice = False
                player_track += 1
                for i in g_free_pawns:
                    if len(list_g_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break
            elif len(g_pawns) == 0 and len(g_free_pawns) != 0 and rng == 6:
                flag_for_dice = False
                player_track += 1
                for i in g_free_pawns:
                    if len(list_g_1) - (1 + i.getIndex()) >= rng:
                        flag_for_dice = True
                        player_track -= 1
                        break

    # here simply creatin the instances of the buttons with class button so that a specific pawn can be used as a button
    # for red pawns
    a, b = piece_r_1.getX_value(), piece_r_1.getY_value()
    b_r_1 = button.Button(a, b, piece_r, 25, 32)
    a, b = piece_r_2.getX_value(), piece_r_2.getY_value()
    b_r_2 = button.Button(a, b, piece_r, 25, 32)
    a, b = piece_r_3.getX_value(), piece_r_3.getY_value()
    b_r_3 = button.Button(a, b, piece_r, 25, 32)
    a, b = piece_r_4.getX_value(), piece_r_4.getY_value()
    b_r_4 = button.Button(a, b, piece_r, 25, 32)
    # for blue pawns
    if t_player != 2:
        a, b = piece_b_1.getX_value(), piece_b_1.getY_value()
        b_b_1 = button.Button(a, b, piece_b, 25, 32)
        a, b = piece_b_2.getX_value(), piece_b_2.getY_value()
        b_b_2 = button.Button(a, b, piece_b, 25, 32)
        a, b = piece_b_3.getX_value(), piece_b_3.getY_value()
        b_b_3 = button.Button(a, b, piece_b, 25, 32)
        a, b = piece_b_4.getX_value(), piece_b_4.getY_value()
        b_b_4 = button.Button(a, b, piece_b, 25, 32)
    # for yellow pawns
    a, b = piece_y_1.getX_value(), piece_y_1.getY_value()
    b_y_1 = button.Button(a, b, piece_y, 25, 32)
    a, b = piece_y_2.getX_value(), piece_y_2.getY_value()
    b_y_2 = button.Button(a, b, piece_y, 25, 32)
    a, b = piece_y_3.getX_value(), piece_y_3.getY_value()
    b_y_3 = button.Button(a, b, piece_y, 25, 32)
    a, b = piece_y_4.getX_value(), piece_y_4.getY_value()
    b_y_4 = button.Button(a, b, piece_y, 25, 32)
    # for green pawns
    if t_player == 4:
        a, b = piece_g_1.getX_value(), piece_g_1.getY_value()
        b_g_1 = button.Button(a, b, piece_g, 25, 32)
        a, b = piece_g_2.getX_value(), piece_g_2.getY_value()
        b_g_2 = button.Button(a, b, piece_g, 25, 32)
        a, b = piece_g_3.getX_value(), piece_g_3.getY_value()
        b_g_3 = button.Button(a, b, piece_g, 25, 32)
        a, b = piece_g_4.getX_value(), piece_g_4.getY_value()
        b_g_4 = button.Button(a, b, piece_g, 25, 32)
    # down from here starting the selection of pawns by clicking

    # red pawn button showing
    r1_clicked = b_r_1.draw_dice(window)
    r2_clicked = b_r_2.draw_dice(window)
    r3_clicked = b_r_3.draw_dice(window)
    r4_clicked = b_r_4.draw_dice(window)
    # red pawn button showing
    if t_player != 2:
        b1_clicked = b_b_1.draw_dice(window)
        b2_clicked = b_b_2.draw_dice(window)
        b3_clicked = b_b_3.draw_dice(window)
        b4_clicked = b_b_4.draw_dice(window)
    # yellow pawn button showing
    y1_clicked = b_y_1.draw_dice(window)
    y2_clicked = b_y_2.draw_dice(window)
    y3_clicked = b_y_3.draw_dice(window)
    y4_clicked = b_y_4.draw_dice(window)
    # red pawn button showing
    if t_player == 4:
        g1_clicked = b_g_1.draw_dice(window)
        g2_clicked = b_g_2.draw_dice(window)
        g3_clicked = b_g_3.draw_dice(window)
        g4_clicked = b_g_4.draw_dice(window)

    # setting up a locater for all possible pawns to be moved
    # for red pawns
    if player == "r" and flag_for_dice and rng == 6:
        if piece_r_1 in r_pawns or piece_r_1 in r_free_pawns:
            if len(list_r_1) - (1 + piece_r_1.getIndex()) >= rng:
                x, y = piece_r_1.getX_value(), piece_r_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_r_2 in r_pawns or piece_r_2 in r_free_pawns:
            if len(list_r_2) - (1 + piece_r_2.getIndex()) >= rng:
                x, y = piece_r_2.getX_value(), piece_r_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_r_3 in r_pawns or piece_r_3 in r_free_pawns:
            if len(list_r_3) - (1 + piece_r_3.getIndex()) >= rng:
                x, y = piece_r_3.getX_value(), piece_r_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_r_4 in r_pawns or piece_r_4 in r_free_pawns:
            if len(list_r_4) - (1 + piece_r_4.getIndex()) >= rng:
                x, y = piece_r_4.getX_value(), piece_r_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)
    elif player == "r" and flag_for_dice and rng != 6:
        if piece_r_1 in r_free_pawns:
            if len(list_r_1) - (1 + piece_r_1.getIndex()) >= rng:
                x, y = piece_r_1.getX_value(), piece_r_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_r_2 in r_free_pawns:
            if len(list_r_2) - (1 + piece_r_2.getIndex()) >= rng:
                x, y = piece_r_2.getX_value(), piece_r_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_r_3 in r_free_pawns:
            if len(list_r_3) - (1 + piece_r_3.getIndex()) >= rng:
                x, y = piece_r_3.getX_value(), piece_r_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_r_4 in r_free_pawns:
            if len(list_r_4) - (1 + piece_r_4.getIndex()) >= rng:
                x, y = piece_r_4.getX_value(), piece_r_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)

    # for blue pawns
    if player == "b" and flag_for_dice and rng == 6:
        if piece_b_1 in b_pawns or piece_b_1 in b_free_pawns:
            if len(list_b_1) - (1 + piece_b_1.getIndex()) >= rng:
                x, y = piece_b_1.getX_value(), piece_b_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_b_2 in b_pawns or piece_b_2 in b_free_pawns:
            if len(list_b_2) - (1 + piece_b_2.getIndex()) >= rng:
                x, y = piece_b_2.getX_value(), piece_b_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_b_3 in b_pawns or piece_b_3 in b_free_pawns:
            if len(list_b_3) - (1 + piece_b_3.getIndex()) >= rng:
                x, y = piece_b_3.getX_value(), piece_b_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_b_4 in b_pawns or piece_b_4 in b_free_pawns:
            if len(list_b_4) - (1 + piece_b_4.getIndex()) >= rng:
                x, y = piece_b_4.getX_value(), piece_b_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)
    elif player == "b" and flag_for_dice and rng != 6:
        if piece_b_1 in b_free_pawns:
            if len(list_b_1) - (1 + piece_b_1.getIndex()) >= rng:
                x, y = piece_b_1.getX_value(), piece_b_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_b_2 in b_free_pawns:
            if len(list_b_2) - (1 + piece_b_2.getIndex()) >= rng:
                x, y = piece_b_2.getX_value(), piece_b_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_b_3 in b_free_pawns:
            if len(list_b_3) - (1 + piece_b_3.getIndex()) >= rng:
                x, y = piece_b_3.getX_value(), piece_b_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_b_4 in b_free_pawns:
            if len(list_b_4) - (1 + piece_b_4.getIndex()) >= rng:
                x, y = piece_b_4.getX_value(), piece_b_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)

    # for yellow pawns
    if player == "y" and flag_for_dice and rng == 6:
        if piece_y_1 in y_pawns or piece_y_1 in y_free_pawns:
            if len(list_y_1) - (1 + piece_y_1.getIndex()) >= rng:
                x, y = piece_y_1.getX_value(), piece_y_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_y_2 in y_pawns or piece_y_2 in y_free_pawns:
            if len(list_y_2) - (1 + piece_y_2.getIndex()) >= rng:
                x, y = piece_y_2.getX_value(), piece_y_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_y_3 in y_pawns or piece_y_3 in y_free_pawns:
            if len(list_y_3) - (1 + piece_y_3.getIndex()) >= rng:
                x, y = piece_y_3.getX_value(), piece_y_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_y_4 in y_pawns or piece_y_4 in y_free_pawns:
            if len(list_y_4) - (1 + piece_y_4.getIndex()) >= rng:
                x, y = piece_y_4.getX_value(), piece_y_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)
    elif player == "y" and flag_for_dice and rng != 6:
        if piece_y_1 in y_free_pawns:
            if len(list_y_1) - (1 + piece_y_1.getIndex()) >= rng:
                x, y = piece_y_1.getX_value(), piece_y_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_y_2 in y_free_pawns:
            if len(list_y_2) - (1 + piece_y_2.getIndex()) >= rng:
                x, y = piece_y_2.getX_value(), piece_y_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_y_3 in y_free_pawns:
            if len(list_y_3) - (1 + piece_y_3.getIndex()) >= rng:
                x, y = piece_y_3.getX_value(), piece_y_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_y_4 in y_free_pawns:
            if len(list_y_4) - (1 + piece_y_4.getIndex()) >= rng:
                x, y = piece_y_4.getX_value(), piece_y_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)

    # for green pawns
    if player == "g" and flag_for_dice and rng == 6:
        if piece_g_1 in g_pawns or piece_g_1 in g_free_pawns:
            if len(list_g_1) - (1 + piece_g_1.getIndex()) >= rng:
                x, y = piece_g_1.getX_value(), piece_g_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_g_2 in g_pawns or piece_g_2 in g_free_pawns:
            if len(list_g_2) - (1 + piece_g_2.getIndex()) >= rng:
                x, y = piece_g_2.getX_value(), piece_g_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_g_3 in g_pawns or piece_g_3 in g_free_pawns:
            if len(list_g_3) - (1 + piece_g_3.getIndex()) >= rng:
                x, y = piece_g_3.getX_value(), piece_g_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_g_4 in g_pawns or piece_g_4 in g_free_pawns:
            if len(list_g_4) - (1 + piece_g_4.getIndex()) >= rng:
                x, y = piece_g_4.getX_value(), piece_g_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)
    elif player == "g" and flag_for_dice and rng != 6:
        if piece_g_1 in g_free_pawns:
            if len(list_g_1) - (1 + piece_g_1.getIndex()) >= rng:
                x, y = piece_g_1.getX_value(), piece_g_1.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 20, 30, 36), 2, 5)
        if piece_g_2 in g_free_pawns:
            if len(list_g_2) - (1 + piece_g_2.getIndex()) >= rng:
                x, y = piece_g_2.getX_value(), piece_g_2.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 20, 30, 36), 2, 5)
        if piece_g_3 in g_free_pawns:
            if len(list_g_3) - (1 + piece_g_3.getIndex()) >= rng:
                x, y = piece_g_3.getX_value(), piece_g_3.getY_value()
                pygame.draw.rect(window, "black", (x - 15, y - 16, 30, 36), 2, 5)
        if piece_g_4 in g_free_pawns:
            if len(list_g_4) - (1 + piece_g_4.getIndex()) >= rng:
                x, y = piece_g_4.getX_value(), piece_g_4.getY_value()
                pygame.draw.rect(window, "black", (x - 11, y - 16, 30, 36), 2, 5)

    # setting up conditions for all pawns related to the player one
    if player == "r" and flag_for_dice and r1_clicked:
        if rng == 6 and piece_r_1.getX_value() == initial_pos_r[0][0] and piece_r_1.getY_value() == \
                initial_pos_r[0][1]:
            r_pawns.remove(piece_r_1)
            r_free_pawns.append(piece_r_1)
            piece_r_1.setX_value(list_r_1[0][0])
            piece_r_1.setY_value(list_r_1[0][1])
            piece_r_1.setIndex(0)
            piece_r_1.notOrigin()
            r1_clicked = False
            flag_for_dice = False
            continue
        index = piece_r_1.getIndex()
        if len(list_r_1) - 1 >= index + rng:
            if not piece_r_1.getOrigin():
                piece_r_1.movement(rng)
                r1_clicked = False
                flag_for_dice = False
                # if the pawn reaches its final position it should get removed from the list of pawns
                if len(list_r_1) - 1 == piece_r_1.getIndex():
                    r_free_pawns.remove(piece_r_1)
                o_pawns = b_free_pawns + y_free_pawns + g_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_r_1.getX_value() and i.getY_value() == piece_r_1.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "r" and flag_for_dice and r2_clicked:
        if rng == 6 and piece_r_2.getX_value() == initial_pos_r[1][0] and piece_r_2.getY_value() == \
                initial_pos_r[1][1]:
            r_pawns.remove(piece_r_2)
            r_free_pawns.append(piece_r_2)
            piece_r_2.setX_value(list_r_2[0][0])
            piece_r_2.setY_value(list_r_2[0][1])
            piece_r_2.setIndex(0)
            piece_r_2.notOrigin()
            flag_for_dice = False
            r2_clicked = False
            continue
        index = piece_r_2.getIndex()
        if len(list_r_2) - 1 >= index + rng:
            if not piece_r_2.getOrigin():
                piece_r_2.movement(rng)
                flag_for_dice = False
                r2_clicked = False
                if len(list_r_2) - 1 == piece_r_2.getIndex():
                    r_free_pawns.remove(piece_r_2)
                o_pawns = b_free_pawns + y_free_pawns + g_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_r_2.getX_value() and i.getY_value() == piece_r_2.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "r" and flag_for_dice and r3_clicked:
        if rng == 6 and piece_r_3.getX_value() == initial_pos_r[2][0] and piece_r_3.getY_value() == \
                initial_pos_r[2][1]:
            r_pawns.remove(piece_r_3)
            r_free_pawns.append(piece_r_3)
            piece_r_3.setX_value(list_r_3[0][0])
            piece_r_3.setY_value(list_r_3[0][1])
            piece_r_3.setIndex(0)
            piece_r_3.notOrigin()
            flag_for_dice = False
            r3_clicked = False
            continue
        index = piece_r_3.getIndex()
        if len(list_r_3) - 1 >= index + rng:
            if not piece_r_3.getOrigin():
                piece_r_3.movement(rng)
                flag_for_dice = False
                r3_clicked = False
                if len(list_r_3) - 1 == piece_r_3.getIndex():
                    r_free_pawns.remove(piece_r_3)
                o_pawns = b_free_pawns + y_free_pawns + g_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_r_3.getX_value() and i.getY_value() == piece_r_3.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "r" and flag_for_dice and r4_clicked:
        if rng == 6 and piece_r_4.getX_value() == initial_pos_r[3][0] and piece_r_4.getY_value() == \
                initial_pos_r[3][1]:
            r_pawns.remove(piece_r_4)
            r_free_pawns.append(piece_r_4)
            piece_r_4.setX_value(list_r_4[0][0])
            piece_r_4.setY_value(list_r_4[0][1])
            piece_r_4.setIndex(0)
            piece_r_4.notOrigin()
            flag_for_dice = False
            r4_clicked = False
            continue
        index = piece_r_4.getIndex()
        if len(list_r_4) - 1 >= index + rng:
            if not piece_r_4.getOrigin():
                piece_r_4.movement(rng)
                flag_for_dice = False
                r4_clicked = False
                if len(list_r_4) - 1 == piece_r_4.getIndex():
                    r_free_pawns.remove(piece_r_4)
                o_pawns = b_free_pawns + y_free_pawns + g_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_r_4.getX_value() and i.getY_value() == piece_r_4.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    # setting up conditions for all pawns related to the player two
    elif player == "b" and flag_for_dice and b1_clicked:
        if rng == 6 and piece_b_1.getX_value() == initial_pos_b[0][0] and piece_b_1.getY_value() == \
                initial_pos_b[0][1]:
            b_pawns.remove(piece_b_1)
            b_free_pawns.append(piece_b_1)
            piece_b_1.setX_value(list_b_1[0][0])
            piece_b_1.setY_value(list_b_1[0][1])
            piece_b_1.setIndex(0)
            piece_b_1.notOrigin()
            b1_clicked = False
            flag_for_dice = False
            continue
        index = piece_b_1.getIndex()
        if len(list_b_1) - 1 >= index + rng:
            if not piece_b_1.getOrigin():
                piece_b_1.movement(rng)
                b1_clicked = False
                flag_for_dice = False
                if len(list_b_1) - 1 == piece_b_1.getIndex():
                    b_free_pawns.remove(piece_b_1)
                o_pawns = y_free_pawns + g_free_pawns + r_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_b_1.getX_value() and i.getY_value() == piece_b_1.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "b" and flag_for_dice and b2_clicked:
        if rng == 6 and piece_b_2.getX_value() == initial_pos_b[1][0] and piece_b_2.getY_value() == \
                initial_pos_b[1][1]:
            b_pawns.remove(piece_b_2)
            b_free_pawns.append(piece_b_2)
            piece_b_2.setX_value(list_b_2[0][0])
            piece_b_2.setY_value(list_b_2[0][1])
            piece_b_2.setIndex(0)
            piece_b_2.notOrigin()
            flag_for_dice = False
            b2_clicked = False
            continue
        index = piece_b_2.getIndex()
        if len(list_b_2) - 1 >= index + rng:
            if not piece_b_2.getOrigin():
                piece_b_2.movement(rng)
                flag_for_dice = False
                b2_clicked = False
                if len(list_b_2) - 1 == piece_b_2.getIndex():
                    b_free_pawns.remove(piece_b_2)
                o_pawns = y_free_pawns + g_free_pawns + r_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_b_2.getX_value() and i.getY_value() == piece_b_2.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "b" and flag_for_dice and b3_clicked:
        if rng == 6 and piece_b_3.getX_value() == initial_pos_b[2][0] and piece_b_3.getY_value() == \
                initial_pos_b[2][1]:
            b_pawns.remove(piece_b_3)
            b_free_pawns.append(piece_b_3)
            piece_b_3.setX_value(list_b_3[0][0])
            piece_b_3.setY_value(list_b_3[0][1])
            piece_b_3.setIndex(0)
            piece_b_3.notOrigin()
            flag_for_dice = False
            b3_clicked = False
            continue
        index = piece_b_3.getIndex()
        if len(list_b_3) - 1 >= index + rng:
            if not piece_b_3.getOrigin():
                piece_b_3.movement(rng)
                flag_for_dice = False
                b3_clicked = False
                if len(list_b_3) - 1 == piece_b_3.getIndex():
                    b_free_pawns.remove(piece_b_3)
                o_pawns = y_free_pawns + g_free_pawns + r_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_b_3.getX_value() and i.getY_value() == piece_b_3.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "b" and flag_for_dice and b4_clicked:
        if rng == 6 and piece_b_4.getX_value() == initial_pos_b[3][0] and piece_b_4.getY_value() == \
                initial_pos_b[3][1]:
            b_pawns.remove(piece_b_4)
            b_free_pawns.append(piece_b_4)
            piece_b_4.setX_value(list_b_4[0][0])
            piece_b_4.setY_value(list_b_4[0][1])
            piece_b_4.setIndex(0)
            piece_b_4.notOrigin()
            flag_for_dice = False
            b4_clicked = False
            continue
        index = piece_b_4.getIndex()
        if len(list_b_4) - 1 >= index + rng:
            if not piece_b_4.getOrigin():
                piece_b_4.movement(rng)
                flag_for_dice = False
                b4_clicked = False
                if len(list_b_4) - 1 == piece_b_4.getIndex():
                    b_free_pawns.remove(piece_b_4)
                o_pawns = y_free_pawns + g_free_pawns + r_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_b_4.getX_value() and i.getY_value() == piece_b_4.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    # setting up conditions for all pawns related to the player three
    elif player == "y" and flag_for_dice and y1_clicked:
        if rng == 6 and piece_y_1.getX_value() == initial_pos_y[0][0] and piece_y_1.getY_value() == \
                initial_pos_y[0][1]:
            y_pawns.remove(piece_y_1)
            y_free_pawns.append(piece_y_1)
            piece_y_1.setX_value(list_y_1[0][0])
            piece_y_1.setY_value(list_y_1[0][1])
            piece_y_1.setIndex(0)
            piece_y_1.notOrigin()
            y1_clicked = False
            flag_for_dice = False
            continue
        index = piece_y_1.getIndex()
        if len(list_y_1) - 1 >= index + rng:
            if not piece_y_1.getOrigin():
                piece_y_1.movement(rng)
                y1_clicked = False
                flag_for_dice = False
                if len(list_y_1) - 1 == piece_y_1.getIndex():
                    y_free_pawns.remove(piece_y_1)
                o_pawns = g_free_pawns + r_free_pawns + b_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_y_1.getX_value() and i.getY_value() == piece_y_1.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "y" and flag_for_dice and y2_clicked:
        if rng == 6 and piece_y_2.getX_value() == initial_pos_y[1][0] and piece_y_2.getY_value() == \
                initial_pos_y[1][1]:
            y_pawns.remove(piece_y_2)
            y_free_pawns.append(piece_y_2)
            piece_y_2.setX_value(list_y_2[0][0])
            piece_y_2.setY_value(list_y_2[0][1])
            piece_y_2.setIndex(0)
            piece_y_2.notOrigin()
            flag_for_dice = False
            y2_clicked = False
            continue
        index = piece_y_2.getIndex()
        if len(list_y_2) - 1 >= index + rng:
            if not piece_y_2.getOrigin():
                piece_y_2.movement(rng)
                flag_for_dice = False
                y2_clicked = False
                if len(list_y_2) - 1 == piece_y_2.getIndex():
                    y_free_pawns.remove(piece_y_2)
                o_pawns = g_free_pawns + r_free_pawns + b_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_y_2.getX_value() and i.getY_value() == piece_y_2.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "y" and flag_for_dice and y3_clicked:
        if rng == 6 and piece_y_3.getX_value() == initial_pos_y[2][0] and piece_y_3.getY_value() == \
                initial_pos_y[2][1]:
            y_pawns.remove(piece_y_3)
            y_free_pawns.append(piece_y_3)
            piece_y_3.setX_value(list_y_3[0][0])
            piece_y_3.setY_value(list_y_3[0][1])
            piece_y_3.setIndex(0)
            piece_y_3.notOrigin()
            flag_for_dice = False
            y3_clicked = False
            continue
        index = piece_y_3.getIndex()
        if len(list_y_3) - 1 >= index + rng:
            if not piece_y_3.getOrigin():
                piece_y_3.movement(rng)
                flag_for_dice = False
                y3_clicked = False
                if len(list_y_3) - 1 == piece_y_3.getIndex():
                    y_free_pawns.remove(piece_y_3)
                o_pawns = g_free_pawns + r_free_pawns + b_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_y_3.getX_value() and i.getY_value() == piece_y_3.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "y" and flag_for_dice and y4_clicked:
        if rng == 6 and piece_y_4.getX_value() == initial_pos_y[3][0] and piece_y_4.getY_value() == \
                initial_pos_y[3][1]:
            y_pawns.remove(piece_y_4)
            y_free_pawns.append(piece_y_4)
            piece_y_4.setX_value(list_y_4[0][0])
            piece_y_4.setY_value(list_y_4[0][1])
            piece_y_4.setIndex(0)
            piece_y_4.notOrigin()
            flag_for_dice = False
            y4_clicked = False
            continue
        index = piece_y_4.getIndex()
        if len(list_y_4) - 1 >= index + rng:
            if not piece_y_4.getOrigin():
                piece_y_4.movement(rng)
                flag_for_dice = False
                y4_clicked = False
                if len(list_y_4) - 1 == piece_y_4.getIndex():
                    y_free_pawns.remove(piece_y_4)
                o_pawns = g_free_pawns + r_free_pawns + b_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_y_4.getX_value() and i.getY_value() == piece_y_4.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    # setting up conditions for all pawns related to the player three
    if player == "g" and flag_for_dice and g1_clicked:
        if rng == 6 and piece_g_1.getX_value() == initial_pos_g[0][0] and piece_g_1.getY_value() == \
                initial_pos_g[0][1]:
            g_pawns.remove(piece_g_1)
            g_free_pawns.append(piece_g_1)
            piece_g_1.setX_value(list_g_1[0][0])
            piece_g_1.setY_value(list_g_1[0][1])
            piece_g_1.setIndex(0)
            piece_g_1.notOrigin()
            g1_clicked = False
            flag_for_dice = False
            continue
        index = piece_g_1.getIndex()
        if len(list_g_1) - 1 >= index + rng:
            if not piece_g_1.getOrigin():
                piece_g_1.movement(rng)
                g1_clicked = False
                flag_for_dice = False
                if len(list_g_1) - 1 == piece_g_1.getIndex():
                    g_free_pawns.remove(piece_g_1)
                o_pawns = r_free_pawns + b_free_pawns + y_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_g_1.getX_value() and i.getY_value() == piece_g_1.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "g" and flag_for_dice and g2_clicked:
        if rng == 6 and piece_g_2.getX_value() == initial_pos_g[1][0] and piece_g_2.getY_value() == \
                initial_pos_g[1][1]:
            g_pawns.remove(piece_g_2)
            g_free_pawns.append(piece_g_2)
            piece_g_2.setX_value(list_g_2[0][0])
            piece_g_2.setY_value(list_g_2[0][1])
            piece_g_2.setIndex(0)
            piece_g_2.notOrigin()
            flag_for_dice = False
            g2_clicked = False
            continue
        index = piece_g_2.getIndex()
        if len(list_g_2) - 1 >= index + rng:
            if not piece_g_2.getOrigin():
                piece_g_2.movement(rng)
                flag_for_dice = False
                g2_clicked = False
                if len(list_g_2) - 1 == piece_g_2.getIndex():
                    g_free_pawns.remove(piece_g_2)
                o_pawns = r_free_pawns + b_free_pawns + y_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_g_2.getX_value() and i.getY_value() == piece_g_2.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "g" and flag_for_dice and g3_clicked:
        if rng == 6 and piece_g_3.getX_value() == initial_pos_g[2][0] and piece_g_3.getY_value() == \
                initial_pos_g[2][1]:
            g_pawns.remove(piece_g_3)
            g_free_pawns.append(piece_g_3)
            piece_g_3.setX_value(list_g_3[0][0])
            piece_g_3.setY_value(list_g_3[0][1])
            piece_g_3.setIndex(0)
            piece_g_3.notOrigin()
            flag_for_dice = False
            g3_clicked = False
            continue
        index = piece_g_3.getIndex()
        if len(list_g_3) - 1 >= index + rng:
            if not piece_g_3.getOrigin():
                piece_g_3.movement(rng)
                flag_for_dice = False
                g3_clicked = False
                if len(list_g_3) - 1 == piece_g_3.getIndex():
                    g_free_pawns.remove(piece_g_3)
                o_pawns = r_free_pawns + b_free_pawns + y_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_g_3.getX_value() and i.getY_value() == piece_g_3.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    elif player == "g" and flag_for_dice and g4_clicked:
        if rng == 6 and piece_g_4.getX_value() == initial_pos_g[3][0] and piece_g_4.getY_value() == \
                initial_pos_g[3][1]:
            g_pawns.remove(piece_g_4)
            g_free_pawns.append(piece_g_4)
            piece_g_4.setX_value(list_g_4[0][0])
            piece_g_4.setY_value(list_g_4[0][1])
            piece_g_4.setIndex(0)
            piece_g_4.notOrigin()
            flag_for_dice = False
            g4_clicked = False
            continue
        index = piece_g_4.getIndex()
        if len(list_g_4) - 1 >= index + rng:
            if not piece_g_4.getOrigin():
                piece_g_4.movement(rng)
                flag_for_dice = False
                g4_clicked = False
                if len(list_g_4) - 1 == piece_g_4.getIndex():
                    g_free_pawns.remove(piece_g_4)
                o_pawns = r_free_pawns + b_free_pawns + y_free_pawns
                for i in o_pawns:
                    if i.getX_value() == piece_g_4.getX_value() and i.getY_value() == piece_g_4.getY_value():
                        clashed.append(i)
                if rng != 6:
                    player_track += 1
                continue

    # a check for the clashed pawns and returning to home
    if len(clashed) != 0:
        for i in clashed:
            if i == piece_r_1:
                piece_r_1 = locate.Location(-1, initial_pos_r[0], True, list_r_1)
                r_pawns.append(piece_r_1)
                r_free_pawns.remove(i)
            elif i == piece_r_2:
                piece_r_2 = locate.Location(-1, initial_pos_r[1], True, list_r_2)
                r_pawns.append(piece_r_2)
                r_free_pawns.remove(i)
            elif i == piece_r_3:
                piece_r_3 = locate.Location(-1, initial_pos_r[2], True, list_r_3)
                r_pawns.append(piece_r_3)
                r_free_pawns.remove(i)
            elif i == piece_r_4:
                piece_r_4 = locate.Location(-1, initial_pos_r[3], True, list_r_4)
                r_pawns.append(piece_r_4)
                r_free_pawns.remove(i)
            elif i == piece_b_1:
                piece_b_1 = locate.Location(-1, initial_pos_b[0], True, list_b_1)
                b_pawns.append(piece_b_1)
                b_free_pawns.remove(i)
            elif i == piece_b_2:
                piece_b_2 = locate.Location(-1, initial_pos_b[1], True, list_b_2)
                b_pawns.append(piece_b_2)
                b_free_pawns.remove(i)
            elif i == piece_b_3:
                piece_b_3 = locate.Location(-1, initial_pos_b[2], True, list_b_3)
                b_pawns.append(piece_b_3)
                b_free_pawns.remove(i)
            elif i == piece_b_4:
                piece_b_4 = locate.Location(-1, initial_pos_b[3], True, list_b_4)
                b_pawns.append(piece_b_4)
                b_free_pawns.remove(i)
            elif i == piece_y_1:
                piece_y_1 = locate.Location(-1, initial_pos_y[0], True, list_y_1)
                y_pawns.append(piece_y_1)
                y_free_pawns.remove(i)
            elif i == piece_y_2:
                piece_y_2 = locate.Location(-1, initial_pos_y[1], True, list_y_2)
                y_pawns.append(piece_y_2)
                y_free_pawns.remove(i)
            elif i == piece_y_3:
                piece_y_3 = locate.Location(-1, initial_pos_y[2], True, list_y_3)
                y_pawns.append(piece_y_3)
                y_free_pawns.remove(i)
            elif i == piece_y_4:
                piece_y_4 = locate.Location(-1, initial_pos_y[3], True, list_y_4)
                y_pawns.append(piece_y_4)
                y_free_pawns.remove(i)
            elif i == piece_g_1:
                piece_g_1 = locate.Location(-1, initial_pos_g[0], True, list_g_1)
                g_pawns.append(piece_g_1)
                g_free_pawns.remove(i)
            elif i == piece_g_2:
                piece_g_2 = locate.Location(-1, initial_pos_g[1], True, list_g_2)
                g_pawns.append(piece_g_2)
                g_free_pawns.remove(i)
            elif i == piece_g_3:
                piece_g_3 = locate.Location(-1, initial_pos_g[2], True, list_g_3)
                g_pawns.append(piece_g_3)
                g_free_pawns.remove(i)
            elif i == piece_g_4:
                piece_g_4 = locate.Location(-1, initial_pos_g[3], True, list_g_4)
                g_pawns.append(piece_g_4)
                g_free_pawns.remove(i)
            clashed.remove(i)

    # drawing rectangles for displaying the place to be clicked for dice
    pygame.draw.rect(window, (255, 255, 255), (460, 550, 40, 40))
    if track % 50 <= 25:
        pygame.draw.rect(window, (0, 0, 0), (455, 545, 50, 50), 8, 3)
    else:
        pygame.draw.rect(window, (0, 0, 0), (455, 545, 50, 50), 10, 3)

    # displaying the random generated number pic of dice untill the pawn is clicked
    if flag_for_dice:
        diced = pygame.image.load(f'dice/{rng}.jpg')
        dice_rectd = diced.get_rect(center=(480, 570))
        window.blit(diced, dice_rectd)

    # down here checking for winner
    if len(r_pawns) == 0 and len(r_free_pawns) == 0:
        won_rect.center = (432, 432)
        window.blit(won_img, won_rect)
        pygame.display.flip()
        time.sleep(5)
        running = False
    if len(b_pawns) == 0 and len(b_free_pawns) == 0:
        won_rect.center = (108, 432)
        window.blit(won_img, won_rect)
        pygame.display.flip()
        time.sleep(5)
        running = False
    if len(y_pawns) == 0 and len(y_free_pawns) == 0:
        won_rect.center = (108, 108)
        window.blit(won_img, won_rect)
        pygame.display.flip()
        time.sleep(5)
        running = False
    if len(g_pawns) == 0 and len(g_free_pawns) == 0:
        won_rect.center = (108, 432)
        window.blit(won_img, won_rect)
        pygame.display.flip()
        time.sleep(5)
        running = False

    pygame.display.update()
    if track >= 2000:
        track = 0
    clock.tick(60)

pygame.quit()
exit()
