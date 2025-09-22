from pico2d import *

# open_canvas()

scale = 3 # 캐릭터 확대 조절
speed = 35 # 캐릭터 이동 속도
FPS = 10 # 애니메이션 속도

tile_width = 27 # 타일 가로, 세로 크기
tile_height = 35

margin_x = 0 # 시트 시작 여백
margin_y = 0

space_x = 0 # 타일마다 여백
space_y = 0

# walk_x = 0
left_limit = 80
walk_x = left_limit
start = 0
end_frame = 6 # 마지막 프레임
edge_hits  = 0  # 모서리 찍은 횟수

frame = 0
frame_time = 1.0 / FPS

# 이미지 크기는 507 * 272
window_width = 800
window_height = 600

TOP_ROW_FROM_TOP = 0   # 걷기부터 시작 (0부터 시작)
draw_y = 100          # 화면에 나오는 y 좌표

start_edge = None
seen_other = False
# -------------------------------- #
 #3번째 애니메이션
EXTRA_ROW    = 2   # 3번째 행
EXTRA_START, EXTRA_END = 1, 17 # 1~17 프레임
# -------------------------------- #
open_canvas(window_width, window_height)
grass = load_image('grass.png')
sheet = load_image('mario_sheet.png')
sheet_h = sheet.h

PAUSE_SEC = 1.0
# -------------------------------- #
def grid_from_top(sheet_h, col, top_row):
    sx = margin_x + col * (tile_width  + space_x)
    sy_from_top = margin_y + top_row * (tile_height + space_y)
    sy = sheet_h - sy_from_top - tile_height
    return (sx, sy, tile_width, tile_height)

def build_span(row, c0, c1):
    return [grid_from_top(sheet_h, c, row) for c in range(c0, c1 + 1)]

direction = 1 # 1: 오른쪽, -1: 왼쪽
# left_limit = 80
right_limit = window_width - 80

# 구르기
ROLL_TOP_ROW    = 0
ROLL_BOTTOM_ROW = 1

ROLL_TOP_START,    ROLL_TOP_END    = 8, 15 # 0~7 걷기, 8~15 구르기
ROLL_BOTTOM_START, ROLL_BOTTOM_END = 8, 15

roll_frames = build_span(ROLL_TOP_ROW,    ROLL_TOP_START,    ROLL_TOP_END) + \
              build_span(ROLL_BOTTOM_ROW, ROLL_BOTTOM_START, ROLL_BOTTOM_END)
# 걷기 프레임
walk_frames = [grid_from_top(sheet_h, c, TOP_ROW_FROM_TOP)
               for c in range(start, end_frame + 1)]
# # 토글
# frames = walk_frames
# use_roll = False
# # edge_hits = 0 # 모서리마다 +1
# # loops_done = 0 # 왕복할 때마다 +1

# -------------------------------- #
extra_frames = build_span(EXTRA_ROW, EXTRA_START, EXTRA_END)

anims = [walk_frames, roll_frames, extra_frames]  # 걷기 → 구르기 → 3행(1~15)
anim_idx = 0
frames = anims[anim_idx]
frame = 0

# -------------------------------- #
while True:
    clear_canvas()
    grass.draw(400, 30)

    # sx, sy, sw, sh = walk_frames[frame]
    sx, sy, sw, sh = frames[frame]
    dw, dh = int(sw * scale), int(sh * scale)

    if direction == 1:
        sheet.clip_draw(sx, sy, sw, sh, walk_x, draw_y, dw, dh)
    else:
        sheet.clip_composite_draw(sx, sy, sw, sh, 0, 'h', walk_x, draw_y, dw, dh)

    update_canvas()
    delay(frame_time)

    frame = (frame + 1) % len(frames)

    walk_x += speed * direction

    if walk_x >= right_limit:
        walk_x = right_limit
        direction = -1
        edge_hits += 1
    elif walk_x <= left_limit:
        walk_x = left_limit
        direction = 1
        edge_hits += 1

    # if edge_hits >= 5:
    #         edge_hits = 0
    #         use_roll = not use_roll
    #         frames = roll_frames if use_roll else walk_frames
    #         frame = 0
    if edge_hits >= 5:
        edge_hits = 0
        anim_idx = (anim_idx + 1) % len(anims)
        frames = anims[anim_idx]
        frame = 0
        delay(PAUSE_SEC)

close_canvas()

