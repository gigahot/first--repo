import pygame
import sys

# 初始化 Pygame
pygame.init()

# 建立視窗
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("我的第一個動畫")

# 設定顏色與初始位置
blue = (50, 100, 255)
x, y = 100, 100
vx, vy = 3, 2

# 主迴圈
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 移動小球
    x += vx
    y += vy

    # 碰到邊界就反彈
    if x < 0 or x > 800:
        vx = -vx
    if y < 0 or y > 600:
        vy = -vy

    # 塗白背景並畫出小球
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, blue, (x, y), 30)
    pygame.display.flip()

    # 控制畫面更新速度
    pygame.time.Clock().tick(60)
