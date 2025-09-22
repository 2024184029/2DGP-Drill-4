from inspect import walktree

from pico2d import *

open_canvas()

character = load_image('mario_sheet.png')

scale = 3 # 캐릭터 확대 조절
speed = 8 # 캐릭터 이동 속도
FPS = 30 # 애니메이션 속도

tile_width = 32 # 타일 가로, 세로 크기
tile_height = 32

margin_x = 0 # 시트 시작 여백
margin_y = 0

space_x = 0 # 타일마다 여백
space_y = 0

walk_x = 0
walk_y = 0
end_frame = 7 # 마지막 프레임

frame = 0
frame_time = 1.0 / FPS

for x in range(0, 800, 10):
    clear_canvas()
    character.clip_draw(frame * 100, 0, 100, 100, x, 90)
    update_canvas()
    frame = (frame + 1) % 8
    delay(0.05)

close_canvas()

