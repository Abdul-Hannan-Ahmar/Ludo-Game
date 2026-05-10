# defining the starting indices of all four pawns for all four colors
initial_pos_r = [[396, 390], [468, 390], [396, 462], [468, 462]]
initial_pos_b = [[72, 390], [144, 390], [72, 462], [144, 462]]
initial_pos_y = [[72, 66], [144, 66], [72, 138], [144, 138]]
initial_pos_g = [[396, 72], [468, 72], [396, 144], [468, 144]]
# defining final positions for all four pawns of all colors
final_pos_r = [[312, 255], [312, 265], [312, 275], [312, 285]]
final_pos_b = [[255, 312], [265, 312], [275, 312], [285, 312]]
final_pos_y = [[228, 255], [228, 265], [228, 275], [228, 285]]
final_pos_g = [[255, 228], [265, 228], [275, 228], [285, 228]]
# the below list is the indices of all the path tiles
list1 = [[486, 306], [450, 306], [414, 306], [378, 306], [342, 306], [306, 342], [306, 378], [306, 414],
         [306, 450], [306, 486], [306, 522], [270, 522], [234, 522], [234, 486], [234, 450], [234, 414],
         [234, 378], [234, 342], [198, 306], [162, 306], [126, 306], [90, 306], [54, 306], [18, 306], 
         [18, 270], [18, 234], [54, 234], [90, 234], [126, 234], [162, 234], [198, 234], [234, 198], 
         [234, 162], [234, 126], [234, 90], [234, 54], [234, 18], [270, 18], [306, 18], [306, 54], 
         [306, 90], [306, 126], [306, 162], [306, 198], [342, 234], [378, 234], [414, 234], [450, 234], 
         [486, 234], [522, 234], [522, 270], [522, 306]]
# the following four list are indices for the colored line of tiles for all red, green, ...
li_r = [[486, 270], [450, 270], [414, 270], [378, 270], [342, 270]]
li_b = [[270, 486], [270, 450], [270, 414], [270, 378], [270, 342]]
li_y = [[54, 270], [90, 270], [126, 270], [162, 270], [198, 270]]
li_g = [[270, 54], [270, 90], [270, 126], [270, 162], [270, 198]]
# defining the whole path for a single color pawn
list_r = list1[:51] + li_r
list_b = list1[13:] + list1[:12] + li_b
list_y = list1[26:] + list1[:25] + li_y
list_g = list1[39:] + list1[:38] + li_g
# # now specifying the index values for red, yellow, ... at colored tiles
# for red tile
list_r[0] = [481, 301]
list_b[39] = [491, 301]
list_y[26] = [481, 311]
list_g[13] = [491, 311]
# for blue tile
list_r[13] = [229, 481]
list_b[0] = [239, 481]
list_y[39] = [229, 491]
list_g[26] = [239, 491]
# for yellow tile
list_r[26] = [49, 229]
list_b[13] = [59, 229]
list_y[0] = [49, 239]
list_g[39] = [59, 239]
# for green tile
list_r[39] = [301, 49]
list_b[26] = [313, 49]
list_y[13] = [301, 59]
list_g[0] = [311, 59]
# defining final indices list for all the pawns of every block
list_r_1 = list_r + [final_pos_r[0]]
list_r_2 = list_r + [final_pos_r[1]]
list_r_3 = list_r + [final_pos_r[2]]
list_r_4 = list_r + [final_pos_r[3]]
list_b_1 = list_b + [final_pos_b[0]]
list_b_2 = list_b + [final_pos_b[1]]
list_b_3 = list_b + [final_pos_b[2]]
list_b_4 = list_b + [final_pos_b[3]]
list_y_1 = list_y + [final_pos_y[0]]
list_y_2 = list_y + [final_pos_y[1]]
list_y_3 = list_y + [final_pos_y[2]]
list_y_4 = list_y + [final_pos_y[3]]
list_g_1 = list_g + [final_pos_g[0]]
list_g_2 = list_g + [final_pos_g[1]]
list_g_3 = list_g + [final_pos_g[2]]
list_g_4 = list_g + [final_pos_g[3]]


def indice_list(list_no):
    if list_no == -3:
        return initial_pos_r
    elif list_no == -2:
        return initial_pos_b
    elif list_no == -1:
        return initial_pos_y
    elif list_no == 0:
        return initial_pos_g
    elif list_no == 1:
        return list_r_1
    elif list_no == 2:
        return list_r_2
    elif list_no == 3:
        return list_r_3
    elif list_no == 4:
        return list_r_4
    elif list_no == 5:
        return list_b_1
    elif list_no == 6:
        return list_b_2
    elif list_no == 7:
        return list_b_3
    elif list_no == 8:
        return list_b_4
    elif list_no == 9:
        return list_y_1
    elif list_no == 10:
        return list_y_2
    elif list_no == 11:
        return list_y_3
    elif list_no == 12:
        return list_y_4
    elif list_no == 13:
        return list_g_1
    elif list_no == 14:
        return list_g_2
    elif list_no == 15:
        return list_g_3
    elif list_no == 16:
        return list_g_4