from inspect import walktree

from pico2d import *

open_canvas()

scale = 3 # 캐릭터 확대 조절
speed = 8 # 캐릭터 이동 속도
FPS = 10 # 애니메이션 속도

tile_width = 30 # 타일 가로, 세로 크기
tile_height = 30

margin_x = 0 # 시트 시작 여백
margin_y = 0

space_x = 0 # 타일마다 여백
space_y = 0

walk_x = 0
start = 0
end_frame = 7 # 마지막 프레임

frame = 0
frame_time = 1.0 / FPS

# 이미지 크기는 507 * 272
window_width = 800
window_height = 600

TOP_ROW_FROM_TOP = 0   # 걷기부터 시작 (0부터 시작)
draw_y = 300          # 화면에 나오는 y 좌표

open_canvas(window_width, window_height)
sheet = load_image('mario_sheet.png')
sheet_h = sheet.h

def grid_from_top(sheet_h, col, top_row):

    sx = margin_x + col * (tile_width + space_x)
    sy_from_top = margin_y + top_row * (tile_height + space_y)
    sy = sheet_h - sy_from_top - tile_height
    return sx, sy, tile_width, tile_height


# 맨 윗줄 0번째 프레임만 잘라서 보이기
sx, sy, sw, sh = grid_from_top(sheet_h, start, TOP_ROW_FROM_TOP)
dw, dh = int(sw * scale), int(sh * scale)

clear_canvas()
sheet.clip_draw(sx, sy, sw, sh, 200, draw_y, dw, dh)
update_canvas()
delay(1.0)

close_canvas()

if __name__ == '__main__':
    main()

