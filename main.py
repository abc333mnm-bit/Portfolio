import pygame
from pygame.locals import *
import random

pygame.init()

SCREEN_X = 900
SCREEN_Y = 600
PAZZLE_LINE_NUM = 7
PAZZLE_UP = 50
PAZZLE_LEFT = 50
BLOCK_SIZE = 50
PAZZLE_START = 2
TARGET_START_X = 650
TARGET_START_Y = 50
LEVEL_START_X = TARGET_START_X
LEVEL_START_Y = TARGET_START_Y + 270
TIME_START_X = TARGET_START_X
TIME_START_Y = TARGET_START_Y + 400
STAGE_NUM = 10
TITLE_LEVEL = -2
ORIENTATION_LEVEL = -1

BLOCK_RED = pygame.image.load("image/block_red.jpg")
BLOCK_BLUE = pygame.image.load("image/block_blue.jpg")
BLOCK_GREEN = pygame.image.load("image/block_green.jpg")
BLOCK_YELLOW = pygame.image.load("image/block_yellow.jpg")
BLOCK_PURPLE = pygame.image.load("image/block_purple.jpg")
BLOCK_QUESTION = pygame.image.load("image/block_question.jpg")
BLOCK_LIST = [BLOCK_RED, BLOCK_BLUE, BLOCK_GREEN, BLOCK_YELLOW, BLOCK_PURPLE, BLOCK_QUESTION]

KEY_LEFT = pygame.image.load("image/key_left.jpg")
KEY_RIGHT = pygame.image.load("image/key_right.jpg")
KEY_UP = pygame.image.load("image/key_up.jpg")
KEY_DOWN = pygame.image.load("image/key_down.jpg")
KEY_LEFT_BAN = pygame.image.load("image/key_left_ban.jpg")
KEY_RIGHT_BAN = pygame.image.load("image/key_right_ban.jpg")
KEY_UP_BAN = pygame.image.load("image/key_up_ban.jpg")
KEY_DOWN_BAN = pygame.image.load("image/key_down_ban.jpg")


KEY_1 = pygame.image.load("image/key_1.jpg")
KEY_2 = pygame.image.load("image/key_2.jpg")
KEY_3 = pygame.image.load("image/key_3.jpg")
KEY_4 = pygame.image.load("image/key_4.jpg")
KEY_5 = pygame.image.load("image/key_5.jpg")
KEY_6 = pygame.image.load("image/key_6.jpg")
KEY_7 = pygame.image.load("image/key_7.jpg")
KEY_Q = pygame.image.load("image/key_q.jpg")
KEY_W = pygame.image.load("image/key_w.jpg")
KEY_E = pygame.image.load("image/key_e.jpg")
KEY_R = pygame.image.load("image/key_r.jpg")
KEY_T = pygame.image.load("image/key_t.jpg")
KEY_Y = pygame.image.load("image/key_y.jpg")
KEY_U = pygame.image.load("image/key_u.jpg")
KEY_1_PRESSED = pygame.image.load("image/key_1_pressed.jpg")
KEY_2_PRESSED = pygame.image.load("image/key_2_pressed.jpg")
KEY_3_PRESSED = pygame.image.load("image/key_3_pressed.jpg")
KEY_4_PRESSED = pygame.image.load("image/key_4_pressed.jpg")
KEY_5_PRESSED = pygame.image.load("image/key_5_pressed.jpg")
KEY_6_PRESSED = pygame.image.load("image/key_6_pressed.jpg")
KEY_7_PRESSED = pygame.image.load("image/key_7_pressed.jpg")
KEY_Q_PRESSED = pygame.image.load("image/key_q_pressed.jpg")
KEY_W_PRESSED = pygame.image.load("image/key_w_PRESSED.jpg")
KEY_E_PRESSED = pygame.image.load("image/key_e_pressed.jpg")
KEY_R_PRESSED = pygame.image.load("image/key_r_pressed.jpg")
KEY_T_PRESSED = pygame.image.load("image/key_t_pressed.jpg")
KEY_Y_PRESSED = pygame.image.load("image/key_y_pressed.jpg")
KEY_U_PRESSED = pygame.image.load("image/key_u_pressed.jpg")

TARGET_FLAME = pygame.image.load("image/target_flame.jpg")
LEVEL_FLAME = pygame.image.load("image/level_flame.jpg")
TIME_FLAME = pygame.image.load("image/time_flame.jpg")

ORIENTATION_PICTURE = pygame.image.load("image/orientation.jpg")

LEVEL_COLOR_NUM = [0, 3, 3, 4, 4, 4, 4, 4, 4, 5, 5]
BOARD_CHANGE_LEVEL = set([1, 3, 5, 9])
LEVEL_TARGET_SIZE = [0, 3, 3, 3, 3, 4, 4, 4, 4, 3, 4]
LEVEL_OJAMA_NUM = [0, 0, 0, 0, 1, 2, 3, 1, 2, 1, 3]
OJAMA_GENRE = ["perm", "ban_board", "ban_key"]
KEY_LIST = ["1", "2", "3", "4", "5", "6", "7", "q", "w", "e", "r", "t", "y"]
HARD_LEVEL = 7

SOUND_GAME_CLEAR = "sound/game_clear.mp3"
SOUND_MOVE_SUCCESS = "sound/move_success.mp3"
SOUND_MOVE_DEFAULT = "sound/move_default.mp3"
SOUND_LEVEL_UP = "sound/level_up.mp3"
SOUND_ORIENTATION = "sound/orientation.mp3"

def sound_effect(sound: str, cnt: int):
    pygame.mixer.music.load(sound)
    pygame.mixer.music.play(cnt)

#キーボード入力の配置を決める
def suffle_key(vertical_flag: bool, horizon_flag: bool) -> list[tuple]:
    Vertical = [(KEY_1, KEY_1_PRESSED, "1"), (KEY_2, KEY_2_PRESSED, "2"), (KEY_3, KEY_3_PRESSED, "3"), (KEY_4, KEY_4_PRESSED, "4"), (KEY_5, KEY_5_PRESSED, "5"), (KEY_6, KEY_6_PRESSED, "6"), (KEY_7, KEY_7_PRESSED, "7")]
    if vertical_flag:
        random.shuffle(Vertical)
    Horizon = [(KEY_Q, KEY_Q_PRESSED, "q"), (KEY_W, KEY_W_PRESSED, "w"), (KEY_E, KEY_E_PRESSED, "e"), (KEY_R, KEY_R_PRESSED, "r"), (KEY_T, KEY_T_PRESSED, "t"), (KEY_Y, KEY_Y_PRESSED, "y"), (KEY_U, KEY_U_PRESSED, "u")]
    if horizon_flag:
        random.shuffle(Horizon)
    return Vertical + Horizon

#ボードを作る
def make_init_board(color_num: int) -> list[list]:
    Board = []
    for i in range(PAZZLE_LINE_NUM):
        Board.append([0] * PAZZLE_LINE_NUM)
    rand = []
    for i in range(PAZZLE_LINE_NUM ** 2):
        rand.append(i % color_num)
    random.shuffle(rand)
    for i in range(PAZZLE_LINE_NUM):
        for j in range(PAZZLE_LINE_NUM):
            Board[i][j] = rand[PAZZLE_LINE_NUM * i + j]
    return Board

def make_board_screen(Board: list[list], ban_board_list: set[tuple], ban_key_list: set[tuple], key_perm: list[int], key_pressed: list[str], screen):
    for i in range(PAZZLE_LINE_NUM):
        for j in range(PAZZLE_LINE_NUM):
            if (j, i) in ban_board_list:
                screen.blit(BLOCK_LIST[len(BLOCK_LIST) - 1], (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + j)))
            else:
                screen.blit(BLOCK_LIST[Board[j][i]], (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + j)))
    for i in range(PAZZLE_LINE_NUM):
        if key_pressed[0] == key_perm[i][2]:
            screen.blit(key_perm[i][1], (PAZZLE_LEFT, PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + i)))
        else:
            screen.blit(key_perm[i][0], (PAZZLE_LEFT, PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + i)))
        if (key_perm[i][2], "r") in ban_key_list:
            screen.blit(KEY_RIGHT_BAN, (PAZZLE_LEFT + BLOCK_SIZE, PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + i)))
        else:
            screen.blit(KEY_RIGHT, (PAZZLE_LEFT + BLOCK_SIZE, PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + i)))
        if (key_perm[i][2], "l") in ban_key_list:
            screen.blit(KEY_LEFT_BAN, (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + PAZZLE_LINE_NUM), PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + i)))
        else:
            screen.blit(KEY_LEFT, (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + PAZZLE_LINE_NUM), PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + i)))
        if key_pressed[0] == key_perm[i + PAZZLE_LINE_NUM][2]:
            screen.blit(key_perm[i + PAZZLE_LINE_NUM][1], (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_UP))
        else:
            screen.blit(key_perm[i + PAZZLE_LINE_NUM][0], (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_UP))
        if (key_perm[i + PAZZLE_LINE_NUM][2], "d") in ban_key_list:
            screen.blit(KEY_DOWN_BAN, (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_UP + BLOCK_SIZE))
        else:
            screen.blit(KEY_DOWN, (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_UP + BLOCK_SIZE))
        if (key_perm[i + PAZZLE_LINE_NUM][2], "u") in ban_key_list:
            screen.blit(KEY_UP_BAN, (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + PAZZLE_LINE_NUM)))
        else:
            screen.blit(KEY_UP, (PAZZLE_LEFT + BLOCK_SIZE * (PAZZLE_START + i), PAZZLE_UP + BLOCK_SIZE * (PAZZLE_START + PAZZLE_LINE_NUM)))

def make_target_screen(target: list[list], target_size: int, screen):
    screen.blit(TARGET_FLAME, (TARGET_START_X, TARGET_START_Y))
    TARGET_BLOCK_START_X = TARGET_START_X + 5 + (BLOCK_SIZE * (4 - target_size)) // 2 #5と45はフレーム分
    TARGET_BLOCK_START_Y = TARGET_START_Y + 45 + (BLOCK_SIZE * (4 - target_size)) // 2
    for i in range(target_size):
        for j in range(target_size):
            screen.blit(BLOCK_LIST[target[j][i]], (TARGET_BLOCK_START_X + BLOCK_SIZE * i, TARGET_BLOCK_START_Y + BLOCK_SIZE * j))

#ターゲットを作る
def make_init_target(Board: list[list], target_size: int) -> list[list]:
    target = []
    for i in range(target_size):
        target.append([0] * target_size)
    rand = []
    for i in range(target_size):
        for j in range(target_size):
            rand.append((i, j))
    while True:
        random.shuffle(rand)
        for i in range(target_size):
            for j in range(target_size):
                y, x = rand[i * target_size + j]
                target[j][i] = Board[x][y]
        if not check_target(Board, target, target_size): 
            break
    return target

#ターゲット一致判定
def check_target(Board: list[list], target: list[list], target_size: int) -> bool:
    for i in range(PAZZLE_LINE_NUM - target_size + 1):
        for j in range(PAZZLE_LINE_NUM - target_size + 1):
            if match_target(Board, target, target_size, i, j):
                return True
    return False

def match_target(Board: list[list], target: list[list], target_size: int, start_x: int, start_y: int) -> bool:
    for i in range(target_size):
        for j in range(target_size):
            if Board[start_x + i][start_y + j] != target[i][j]:
                return False
    return True

#盤面操作
def Board_Rotate(Board: list[list], key_pressed: list[str], key_perm: list[tuple], ban_key_list: set[tuple]) -> list[list]:
    if (key_pressed[0], key_pressed[1]) in ban_key_list:
        sound_effect(SOUND_MOVE_DEFAULT, 1)
        return Board
    id_row_column = -1
    for i in range(2 * PAZZLE_LINE_NUM):
        if key_pressed[0] == key_perm[i][2]:
            id_row_column = i
            break
    #print(id_row_column)
    flag = False
    if 0 <= id_row_column < PAZZLE_LINE_NUM: #垂直方向の場合
        if key_pressed[1] == "l":
            swap = [0] * PAZZLE_LINE_NUM
            for i in range(PAZZLE_LINE_NUM):
                swap[i] = Board[id_row_column][i]
            for i in range(PAZZLE_LINE_NUM):
                Board[id_row_column][(i - 1) % PAZZLE_LINE_NUM] = swap[i]
            flag = True
        elif key_pressed[1] == "r":
            swap = [0] * PAZZLE_LINE_NUM
            for i in range(PAZZLE_LINE_NUM):
                swap[i] = Board[id_row_column][i]
            for i in range(PAZZLE_LINE_NUM):
                Board[id_row_column][(i + 1) % PAZZLE_LINE_NUM] = swap[i]
            flag = True
    elif id_row_column < 2 * PAZZLE_LINE_NUM:
        if key_pressed[1] == "d":
            swap = [0] * PAZZLE_LINE_NUM
            for i in range(PAZZLE_LINE_NUM):
                swap[i] = Board[i][id_row_column - PAZZLE_LINE_NUM]
            for i in range(PAZZLE_LINE_NUM):
                Board[(i + 1) % PAZZLE_LINE_NUM][id_row_column - PAZZLE_LINE_NUM] = swap[i]
                flag = True
        elif key_pressed[1] == "u":
            swap = [0] * PAZZLE_LINE_NUM
            for i in range(PAZZLE_LINE_NUM):
                swap[i] = Board[i][id_row_column - PAZZLE_LINE_NUM]
            for i in range(PAZZLE_LINE_NUM):
                Board[(i - 1) % PAZZLE_LINE_NUM][id_row_column - PAZZLE_LINE_NUM] = swap[i]
            flag = True
    if flag:
        sound_effect(SOUND_MOVE_SUCCESS, 1)
    else:
        sound_effect(SOUND_MOVE_DEFAULT, 1)
    return Board                

#レベルデザイン
def make_level_stage(Board: list[list], color_num: int, target: int, target_size: int, level: int, vertical_flag: bool, horizon_flag: bool, ban_board_list: set[tuple], ban_key_list: set[tuple]):
    level += 1
    target = []
    for i in range(target_size):
        target.append([-1] * target_size)
    if not(1 <= level <= STAGE_NUM):
        return Board, color_num, target, target_size, level, vertical_flag, horizon_flag, ban_board_list, ban_key_list
    sound_effect(SOUND_LEVEL_UP, 1)
    target_size = LEVEL_TARGET_SIZE[level]
    color_num = LEVEL_COLOR_NUM[level]
    vertical_flag = False
    horizon_flag = False
    ban_board_list = set()
    ban_key_list = set()
    if level in BOARD_CHANGE_LEVEL:
        Board = make_init_board(color_num)
    target = make_init_target(Board, target_size)
    ojama_num = LEVEL_OJAMA_NUM[level]
    ojama_set = random.sample(OJAMA_GENRE, ojama_num)
    if "perm" in ojama_set:
        if level < HARD_LEVEL:
            coin = random.randint(0, 1)
            if coin == 0:
                vertical_flag = True
            else:
                horizon_flag = True
        else:
            vertical_flag = True
            horizon_flag = True
    if "ban_board" in ojama_set:
        if level < HARD_LEVEL:
            ban_size = 2
        else:
            ban_size = 3
        start_x = random.randint(0, PAZZLE_LINE_NUM- ban_size - 1)
        start_y = random.randint(0, PAZZLE_LINE_NUM- ban_size - 1)
        for i in range(ban_size):
            for j in range(ban_size):
                ban_board_list.add((start_x + i, start_y + j))
    if "ban_key" in ojama_set:
        if level < HARD_LEVEL:
            ban_size = 2
        else:
            ban_size = 4
        ban_key = random.sample(KEY_LIST, ban_size)
        for key in ban_key:
            if key.isalpha():
                coin = random.randint(0, 1)
                if coin == 0:
                    ban_key_list.add((key, "d"))
                else:
                    ban_key_list.add((key, "u"))
            else:
                coin = random.randint(0, 1)
                if coin == 0:
                    ban_key_list.add((key, "l"))
                else:
                    ban_key_list.add((key, "r"))
    return Board, color_num, target, target_size, level, vertical_flag, horizon_flag, ban_board_list, ban_key_list
            

def make_level_screen(level: int, screen, FONT):
    screen.blit(LEVEL_FLAME, (LEVEL_START_X, LEVEL_START_Y))
    text_level = FONT.render(str(level), True, (255, 255, 255))
    M = 95 - 5 * 1 * (level >= 10)
    screen.blit(text_level, (LEVEL_START_X + M, LEVEL_START_Y + 60))

#タイマー関連
def timetoMMSS(time: int) -> str:
    M = time // 60
    S = time % 60
    if M > 999:
        M = 999
        S = 59
    M = str(M)
    S = str(S)
    if len(S) == 1:
        S = "0" + S
    return M + " : " + S

def make_time_screen(MMSS: str, screen, FONT):
    screen.blit(TIME_FLAME, (TIME_START_X, TIME_START_Y))
    text_level = FONT.render(MMSS, True, (255, 255, 255))
    if len(MMSS) < 6:
        M = 80
    elif len(MMSS) < 7:
        M = 75
    else:
        M = 70
    screen.blit(text_level, (TIME_START_X + M, TIME_START_Y + 60))

FONT_120 = pygame.font.Font(None, 120)
FONT_50 = pygame.font.Font(None, 50)

color_num = 4
target_size = 4
vertical_flag = False
horizon_flag = False
level = -2
key_perm = suffle_key(vertical_flag, horizon_flag)
Board = make_init_board(color_num)
target = make_init_target(Board, target_size)
ban_board_list = set()
ban_key_list = set()
key_pressed = ["-", "-"]
screen = pygame.display.set_mode((SCREEN_X, SCREEN_Y)) 
pygame.display.set_caption("NANA CUBES")
running = True
start_time = pygame.time.get_ticks()
end_flag = False
orientation_flag = False
while running:
    screen.fill((0, 0, 150))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and (level < 0):
                level += 1
            if event.key == pygame.K_z and (level > TITLE_LEVEL):
                level = TITLE_LEVEL
                orientation_flag = False
            #if event.key == pygame.K_m:
                #level += 1
            if event.key == pygame.K_1: 
                #level += 1
                key_pressed[0] = "1"
            if event.key == pygame.K_2: 
                key_pressed[0] = "2"
            if event.key == pygame.K_3: 
                key_pressed[0] = "3"
            if event.key == pygame.K_4: 
                key_pressed[0] = "4"
            if event.key == pygame.K_5: 
                key_pressed[0] = "5"
            if event.key == pygame.K_6: 
                key_pressed[0] = "6"
            if event.key == pygame.K_7: 
                key_pressed[0] = "7"
            if event.key == pygame.K_q: 
                key_pressed[0] = "q"
            if event.key == pygame.K_w: 
                key_pressed[0] = "w"
            if event.key == pygame.K_e: 
                key_pressed[0] = "e"
            if event.key == pygame.K_r: 
                key_pressed[0] = "r"
            if event.key == pygame.K_t: 
                key_pressed[0] = "t"
            if event.key == pygame.K_y: 
                key_pressed[0] = "y"
            if event.key == pygame.K_u: 
                key_pressed[0] = "u"
            if event.key == pygame.K_DOWN and key_pressed[0] != "-":
                key_pressed[1] = "d"
                #print(key_pressed, key_perm)
                if 1 <= level <= STAGE_NUM:
                    Board = Board_Rotate(Board, key_pressed, key_perm, ban_key_list)
                key_pressed = ["-", "-"]
            if event.key == pygame.K_UP and key_pressed[0] != "-":
                key_pressed[1] = "u"
                #print(key_pressed, key_perm)
                if 1 <= level <= STAGE_NUM:
                    Board = Board_Rotate(Board, key_pressed, key_perm, ban_key_list)
                key_pressed = ["-", "-"]
            if event.key == pygame.K_LEFT and key_pressed[0] != "-":
                key_pressed[1] = "l"
                #print(key_pressed, key_perm)
                if 1 <= level <= STAGE_NUM:
                    Board = Board_Rotate(Board, key_pressed, key_perm, ban_key_list)
                key_pressed = ["-", "-"]
            if event.key == pygame.K_RIGHT and key_pressed[0] != "-":
                key_pressed[1] = "r"
                #print(key_pressed, key_perm)
                if 1 <= level <= STAGE_NUM:
                    Board = Board_Rotate(Board, key_pressed, key_perm, ban_key_list)
                key_pressed = ["-", "-"]                        
    make_board_screen(Board, ban_board_list, ban_key_list, key_perm, key_pressed, screen)
    make_target_screen(target, target_size, screen)
    make_level_screen(level, screen, FONT_50)
    if level > 0:
        time = (pygame.time.get_ticks() - start_time) // 1000
        MMSS = timetoMMSS(time)
        make_time_screen(MMSS, screen, FONT_50)
    if check_target(Board, target, target_size):
        if 1 <= level <= STAGE_NUM:
            Board, color_num, target, target_size, level, vertical_flag, horizon_flag, ban_board_list, ban_key_list = make_level_stage(Board, color_num, target, target_size, level, vertical_flag, horizon_flag, ban_board_list, ban_key_list)
            key_perm = suffle_key(vertical_flag, horizon_flag)
        #print(level)
    if level == 0:
        Board, color_num, target, target_size, level, vertical_flag, horizon_flag, ban_board_list, ban_key_list = make_level_stage(Board, color_num, target, target_size, level, vertical_flag, horizon_flag, ban_board_list, ban_key_list)
        key_perm = suffle_key(vertical_flag, horizon_flag)
        key_pressed = ["-", "-"]
        start_time = pygame.time.get_ticks()
        end_flag = False
    if level > STAGE_NUM:
        if not end_flag:
            end_flag = True
            MMSS_result = MMSS
            sound_effect(SOUND_GAME_CLEAR, 1)
        screen.fill((255, 0, 0))
        text_game_clear = FONT_120.render("GAME CLEAR!", True, (255, 255, 255))
        text_game_time = FONT_50.render("Time: " + MMSS_result, True, (255, 255, 255))
        screen.blit(text_game_clear, (150, 150))
        screen.blit(text_game_time, (350, 350))
    if level <= TITLE_LEVEL:
        screen.fill((255, 0, 0))
        text_game_title = FONT_120.render("NANA CUBES", True, (255, 255, 255))
        text_game_press = FONT_50.render("Press Space", True, (255, 255, 255))
        screen.blit(text_game_title, (150, 150))
        screen.blit(text_game_press, (350, 350))
    if level == ORIENTATION_LEVEL:
        screen.fill((255, 255, 255))
        screen.blit(ORIENTATION_PICTURE, (100, 50))
        if not orientation_flag:
            orientation_flag = True
            sound_effect(SOUND_ORIENTATION, 1)        
    pygame.display.update()

pygame.quit()