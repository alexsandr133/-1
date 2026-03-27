from ursina import *
import random
import time
import os

enemies = []
enemy_spawn_timer = 0
enemy_spawn_interval = 2.0  # Появляются реже (было 1.5)

enemy_textures = [
    'assets/enemies/enemyRed1.png',
    'assets/enemies/enemyBlue1.png',
    'assets/enemies/enemyGreen1.png',
    'assets/enemies/enemyBlack1.png'
]

valid_textures = []
for tex in enemy_textures:
    if os.path.exists(tex):
        valid_textures.append(tex)

if not valid_textures:
    print("ВНИМАНИЕ: Картинки врагов не найдены!")
    valid_textures = None


def get_random_enemy_texture():
    if valid_textures:
        return random.choice(valid_textures)
    return None


def spawn_enemy():
    start_x = random.uniform(-0.8, 0.8)
    start_y = 1.2

    texture_path = get_random_enemy_texture()

    if texture_path:
        enemy = Sprite(
            texture=texture_path,
            position=(start_x, start_y),
            scale=0.06,
            parent=camera.ui,
            z=5
        )
    else:
        enemy = Entity(
            model='quad',
            color=color.red,
            scale=(0.04, 0.04),
            position=(start_x, start_y),
            parent=camera.ui,
            z=5
        )

    # ОЧЕНЬ МЕДЛЕННАЯ СКОРОСТЬ (было 1.5 - 3)
    enemy.speed = random.uniform(0.8, 1.5)

    enemy.hp = 1
    enemies.append(enemy)


def update_enemies(bullets):
    global enemy_spawn_timer, enemy_spawn_interval

    enemy_spawn_timer += time.dt
    if enemy_spawn_timer >= enemy_spawn_interval:
        spawn_enemy()
        enemy_spawn_timer = 0

        # Усложнение очень медленное
        if enemy_spawn_interval > 1.0:
            enemy_spawn_interval -= 0.005

    for i in range(len(enemies) - 1, -1, -1):
        e = enemies[i]
        e.y -= e.speed * time.dt

        if e.y < -1.5:
            destroy(e)
            enemies.pop(i)
            continue

        hit = False
        for b_index in range(len(bullets) - 1, -1, -1):
            bullet = bullets[b_index]

            dist = distance(e.position, bullet.position)

            if dist < 0.08:
                destroy(bullet)
                if hasattr(bullet, 'glow'):
                    destroy(bullet.glow)
                bullets.pop(b_index)

                e.hp -= 1
                if e.hp <= 0:
                    destroy(e)
                    enemies.pop(i)
                hit = True
                break

        if hit:
            break


def clear_enemies():
    for e in enemies:
        destroy(e)
    enemies.clear()
    global enemy_spawn_timer, enemy_spawn_interval
    enemy_spawn_timer = 0
    enemy_spawn_interval = 2.0
