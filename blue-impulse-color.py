import pygame
import sys
import random

# 初期化
pygame.init()

# 画面設定
WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blue Impulse Color Smoke Simulation")
clock = pygame.time.Clock()

# カラー定義 (五輪・カラースモークの5色)
# ※黒は背景が黒だと見えないため、背景を空（水色）、スモークの黒をグレー寄りに設定
BG_COLOR = (135, 206, 235)     # スカイブルー
SMOKE_COLORS = [
    (0, 129, 200),    # 青
    (252, 177, 49),   # 黄
    (30, 30, 30),     # 黒 (チャコール)
    (0, 166, 81),     # 緑
    (238, 51, 78)     # 赤
]
JET_COLOR = (240, 240, 240)    # 機体の色 (白)

# 航空機クラス
class Jet:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.speed = 4
        self.smoke_particles = []  # スモークの軌跡を保持

    def update(self):
        # 左から右へ移動
        self.x += self.speed
        
        # 飛行中の微細なブレ（リアルな表現用）
        self.y += random.uniform(-0.5, 0.5)

        # スモークの粒子を追加 (座標と不透明度)
        # 後方に少しずつ広がるように、半径の初期値や広がりを設定
        self.smoke_particles.append({"x": self.x - 10, "y": self.y, "radius": 5})

        # 画面外に出たら左端に戻る（ループ処理）
        if self.x > WIDTH + 50:
            self.x = -50
            self.smoke_particles.clear()

        # スモークのサイズを徐々に大きくして拡散を表現
        for p in self.smoke_particles:
            p["radius"] += 0.1

    def draw(self, surface):
        # 1. スモークの描画
        for p in self.smoke_particles:
            # 徐々に薄くなるような表現（簡易版：重なりによるグラデーション）
            pygame.draw.circle(surface, self.color, (int(p["x"]), int(p["y"])), int(p["radius"]))

        # 2. 機体の描画（シンプルな三角形）
        jet_points = [
            (self.x + 15, self.y),       # 機首
            (self.x - 15, self.y - 8),   # 左翼後端
            (self.x - 10, self.y),       # 機体後部
            (self.x - 15, self.y + 8)    # 右翼後端
        ]
        pygame.draw.polygon(surface, JET_COLOR, jet_points)

# 5機のブルーインパルスを生成 (縦に並べて異なる色を割り当て)
jets = []
start_y = 150
spacing = 70

for i in range(5):
    # 隊形を少し斜め（エシェロン風）にするため、X座標をずらして配置
    jets.append(Jet(x=100 - (i * 30), y=start_y + (i * spacing), color=SMOKE_COLORS[i]))

# メインループ
running = True
while running:
    screen.fill(BG_COLOR)

    # イベント処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 更新と描画
    for jet in jets:
        jet.update()
        jet.draw(screen)

    pygame.display.flip()
    clock.tick(60)  # 60 FPS

pygame.quit()
sys.exit()
