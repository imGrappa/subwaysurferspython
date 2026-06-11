from ursina import *
import random

app = Ursina()

window.color = color.rgb(140, 200, 255)
camera.position = (0, 4, -10)
camera.rotation_x = 17
Sky()
DirectionalLight(y=2, z=3, rotation=(45, -45, 0))

lanes = [-2, 0, 2]
lane = 1
speed = 14
game_over = False

player = Entity(
    model = "cube", color=color.orange,
    scale=(0.52, 0.9, 0.52), position = (0,1,-4),
    collider = "box", origin_y = -.5
)

road = Entity(model="cube", color=color.dark_gray, scale=(8, .2,
50), position=(0,0,10))
lines = [Entity(model="cube", color=color.white33, scale=(.12,.02, 3), position=(x, .11, z)) for x in (-1, 1) for z in range(-5, 45, 6)]

obstacles = [
    Entity(
        model="cube", color=color.red,
        scale=(0.9, 1.2, random.choice((3.6, 4.6))),
        position=(random.choice(lanes), 1, z),
        collider="box"
    )
    for z in range(18, 48, 10)
]

def input(key):
    global lane
    if key == "a" and lane > 0:
        lane -= 1
    elif key == "d" and lane < 2:
        lane += 1

def update():
    global speed, game_over
    if game_over:
        return
    
    player.x = lerp(player.x, lanes[lane], 8 * time.dt)
    speed += time.dt * .15

    for line in lines:
        line.z -= speed * time.dt
        if line.z < -8:
            line.z += 48

    for obstacle in obstacles:
        obstacle.z -= speed * time.dt

        if obstacle.z < -8:
            obstacle.z = 40 + random.randint(0, 8)
            obstacle.x = random.choice(lanes)
            obstacle.scale_z = random.choice((3.6, 4.6))

        if player.intersects(obstacle).hit:
            game_over = True
            Text("Game Over", origin=(0,0), scale=3, background=True)

app.run()