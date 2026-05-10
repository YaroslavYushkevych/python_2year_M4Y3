from pygame import *

init()

window_size = 1000, 800
window = display.set_mode(window_size)
display.set_caption("Main")
clock = time.Clock()

player = Rect(200, 200, 50, 50)
player_speed = 5

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    draw.rect(window, (0, 0, 255), player)

    keys = key.get_pressed()
    if keys[K_w]:
        player.y -= player_speed
    if keys[K_s]:
        player.y += player_speed
    if keys[K_a]:
        player.x -= player_speed
    if keys[K_d]:
        player.x += player_speed

    display.update()
    clock.tick(60)




