from ursina import *
import random
import math
import time

game_active = False
player_entity = None
stars = []

game_scene = Entity(enabled=False)


def create_stars():
    stars.clear()
    for i in range(150):
        star = Entity(
            model='quad',
            color=color.rgba(255, 255, 255, random.randint(100, 255)),
            scale=0.05 + random.random() * 0.1,
            position=(
                random.uniform(-10, 10),
                random.uniform(-6, 6),
                random.uniform(5, 50)
            ),
            parent=game_scene
        )
        stars.append(star)


def get_player_texture_path():
    try:
        from shop import get_equipped_ship, get_equipped_skin, skins_catalog, ships_catalog

        equipped_skin_id = get_equipped_skin()
        skin_data = next((item for item in skins_catalog if item['id'] == equipped_skin_id), None)

        if skin_data and 'image' in skin_data:
            return skin_data['image']

        equipped_ship_id = get_equipped_ship()
        ship_data = next((item for item in ships_catalog if item['id'] == equipped_ship_id), None)

        if ship_data and 'image' in ship_data:
            return ship_data['image']

    except Exception as e:
        print(f"Ошибка получения текстуры: {e}")

    return 'assets/ships/playerShip1_orange.png'


def start_game():
    global game_active, player_entity

    print("=== ЗАПУСК ИГРЫ ===")
    game_active = True

    game_scene.enabled = True

    if not stars:
        create_stars()
    else:
        for star in stars:
            star.enabled = True

    texture_path = get_player_texture_path()
    print(f"Загрузка корабля игрока: {texture_path}")

    if player_entity:
        player_entity.destroy()

    player_entity = Sprite(
        texture=texture_path,
        position=(0.1, -0.25),
        scale=0.15,
        parent=camera.ui,
        z=10
    )

    player_entity.origin_x = 0.5
    player_entity.origin_y = 0.5

    print("Игрок создан и готов к полету!")


def update_game_logic():
    if not game_active:
        return

    if held_keys['escape']:
        stop_game()
        from main_menu import show_main_menu
        show_main_menu()
        return

    for star in stars:
        star.z -= 30 * time.dt
        if star.z < 1:
            star.z = random.uniform(40, 60)
            star.x = random.uniform(-10, 10)
            star.y = random.uniform(-6, 6)

    if player_entity:
        target_x = player_entity.x

        if held_keys['mouse left'] or True:
            target_x = mouse.x * 0.8

        speed = 10 * time.dt
        if held_keys['arrow_right'] or held_keys['d']:
            target_x += speed
        if held_keys['arrow_left'] or held_keys['a']:
            target_x -= speed

        target_x = clamp(target_x, -0.85, 0.85)

        player_entity.x = lerp(player_entity.x, target_x, 10 * time.dt)

        tilt = (target_x - player_entity.x) * -20
        player_entity.rotation_z = tilt

        player_entity.y = -0.25 + math.sin(time.time() * 3) * 0.015


def stop_game():
    global game_active
    print("=== ОСТАНОВКА ИГРЫ ===")
    game_active = False
    game_scene.enabled = False
    if player_entity:
        player_entity.enabled = False
from ursina import *
import random
import math
import time

game_active = False
player_entity = None
stars = []
bullets = []

game_scene = Entity(enabled=False)

last_shot_time = 0
shoot_delay = 0.25

def create_stars():
    stars.clear()
    # Увеличиваем разброс звезд, чтобы мир казался шире
    for i in range(200):
        star = Entity(
            model='quad',
            color=color.rgba(255, 255, 255, random.randint(100, 255)),
            scale=0.03 + random.random() * 0.08,  # Звезды чуть меньше
            position=(
                random.uniform(-15, 15),  # Шире разброс по X
                random.uniform(-8, 8),  # Шире разброс по Y
                random.uniform(10, 60)  # Глубже поле зрения
            ),
            parent=game_scene
        )
        stars.append(star)


def get_player_texture_path():
    try:
        from shop import get_equipped_ship, get_equipped_skin, skins_catalog, ships_catalog

        equipped_skin_id = get_equipped_skin()
        skin_data = next((item for item in skins_catalog if item['id'] == equipped_skin_id), None)

        if skin_data and 'image' in skin_data:
            return skin_data['image']

        equipped_ship_id = get_equipped_ship()
        ship_data = next((item for item in ships_catalog if item['id'] == equipped_ship_id), None)

        if ship_data and 'image' in ship_data:
            return ship_data['image']

    except Exception as e:
        print(f"Ошибка получения текстуры: {e}")

    return 'assets/ships/playerShip1_orange.png'


def shoot():
    global last_shot_time
    current_time = time.time()

    if current_time - last_shot_time < shoot_delay:
        return

    if not player_entity:
        return

    start_x = player_entity.x
    start_y = player_entity.y + 0.14

    # МИНИ-ЛАЗЕР: Очень тонкий и короткий
    bullet = Entity(
        model='quad',
        color=color.rgba(255, 255, 0, 255),
        scale=(0.008, 0.08),  # ОЧЕНЬ тонкий (0.008) и короткий (0.08)
        position=(start_x, start_y),
        parent=camera.ui,
        z=9
    )

    # Свечение тоже уменьшаем пропорционально
    glow = Entity(
        model='quad',
        color=color.rgba(255, 200, 0, 100),
        scale=(0.025, 0.12),  # Меньше свечение
        position=(start_x, start_y),
        parent=camera.ui,
        z=8
    )

    bullet.glow = glow
    bullets.append(bullet)
    last_shot_time = current_time


def start_game():
    global game_active, player_entity, bullets, last_shot_time

    print("=== ЗАПУСК ИГРЫ ===")
    game_active = True
    last_shot_time = 0

    for b in bullets:
        destroy(b)
        if hasattr(b, 'glow'):
            destroy(b.glow)
    bullets.clear()

    game_scene.enabled = True

    if not stars:
        create_stars()
    else:
        for star in stars:
            star.enabled = True

    texture_path = get_player_texture_path()
    print(f"Загрузка корабля игрока: {texture_path}")

    if player_entity:
        destroy(player_entity)

    player_entity = Sprite(
        texture=texture_path,
        position=(0.1, -0.25),
        scale=0.12,  # Чуть уменьшили сам корабль, чтобы соответствовал масштабу мира
        parent=camera.ui,
        z=10
    )

    player_entity.origin_x = 0.5
    player_entity.origin_y = 0.5

    print("Игрок создан!")


def update_game_logic():
    global last_shot_time

    if not game_active:
        return

    if held_keys['escape']:
        stop_game()
        from main_menu import show_main_menu
        show_main_menu()
        return

    if mouse.left:
        shoot()

    for star in stars:
        star.z -= 30 * time.dt
        if star.z < 1:
            star.z = random.uniform(50, 70)  # Перерождение звезд дальше
            star.x = random.uniform(-15, 15)
            star.y = random.uniform(-8, 8)

    for i in range(len(bullets) - 1, -1, -1):
        b = bullets[i]

        speed = 5 * time.dt
        b.y += speed
        if hasattr(b, 'glow'):
            b.glow.y += speed

        if b.y > 1.5:
            destroy(b)
            if hasattr(b, 'glow'):
                destroy(b.glow)
            bullets.pop(i)

    if player_entity:
        target_x = player_entity.x
        target_x = mouse.x * 0.8

        speed = 10 * time.dt
        if held_keys['arrow_right'] or held_keys['d']:
            target_x += speed
        if held_keys['arrow_left'] or held_keys['a']:
            target_x -= speed

        target_x = clamp(target_x, -0.85, 0.85)

        player_entity.x = lerp(player_entity.x, target_x, 10 * time.dt)

        tilt = (target_x - player_entity.x) * -20
        player_entity.rotation_z = tilt

        player_entity.y = -0.25 + math.sin(time.time() * 3) * 0.015


def stop_game():
    global game_active
    print("=== ОСТАНОВКА ИГРЫ ===")
    game_active = False
    game_scene.enabled = False
    if player_entity:
        destroy(player_entity)

    for b in bullets:
        destroy(b)
        if hasattr(b, 'glow'):
            destroy(b.glow)
    bullets.clear()
from ursina import *
import random
import math
import time
from enemies import update_enemies, clear_enemies

game_active = False
player_entity = None
stars = []
bullets = []

game_scene = Entity(enabled=False)

last_shot_time = 0
shoot_delay = 0.25


def create_stars():
    stars.clear()
    for i in range(200):
        star = Entity(
            model='quad',
            color=color.rgba(255, 255, 255, random.randint(100, 255)),
            scale=0.03 + random.random() * 0.08,
            position=(
                random.uniform(-15, 15),
                random.uniform(-8, 8),
                random.uniform(10, 60)
            ),
            parent=game_scene
        )
        stars.append(star)


def get_player_texture_path():
    try:
        from shop import get_equipped_ship, get_equipped_skin, skins_catalog, ships_catalog

        equipped_skin_id = get_equipped_skin()
        skin_data = next((item for item in skins_catalog if item['id'] == equipped_skin_id), None)

        if skin_data and 'image' in skin_data:
            return skin_data['image']

        equipped_ship_id = get_equipped_ship()
        ship_data = next((item for item in ships_catalog if item['id'] == equipped_ship_id), None)

        if ship_data and 'image' in ship_data:
            return ship_data['image']

    except Exception as e:
        print(f"Ошибка получения текстуры: {e}")

    return 'assets/ships/playerShip1_orange.png'


def shoot():
    global last_shot_time
    current_time = time.time()

    if current_time - last_shot_time < shoot_delay:
        return

    if not player_entity:
        return

    start_x = player_entity.x
    start_y = player_entity.y + 0.14

    bullet = Entity(
        model='quad',
        color=color.rgba(255, 255, 0, 255),
        scale=(0.008, 0.08),
        position=(start_x, start_y),
        parent=camera.ui,
        z=9
    )

    glow = Entity(
        model='quad',
        color=color.rgba(255, 200, 0, 100),
        scale=(0.025, 0.12),
        position=(start_x, start_y),
        parent=camera.ui,
        z=8
    )

    bullet.glow = glow
    bullets.append(bullet)
    last_shot_time = current_time


def start_game():
    global game_active, player_entity, bullets, last_shot_time

    print("=== ЗАПУСК ИГРЫ ===")
    game_active = True
    last_shot_time = 0

    for b in bullets:
        destroy(b)
        if hasattr(b, 'glow'):
            destroy(b.glow)
    bullets.clear()

    clear_enemies()

    game_scene.enabled = True

    if not stars:
        create_stars()
    else:
        for star in stars:
            star.enabled = True

    texture_path = get_player_texture_path()
    print(f"Загрузка корабля игрока: {texture_path}")

    if player_entity:
        destroy(player_entity)

    player_entity = Sprite(
        texture=texture_path,
        position=(0.1, -0.25),
        scale=0.12,
        parent=camera.ui,
        z=10
    )

    player_entity.origin_x = 0.5
    player_entity.origin_y = 0.5

    print("Игрок создан!")


def update_game_logic():
    global last_shot_time

    if not game_active:
        return

    if held_keys['escape']:
        stop_game()
        from main_menu import show_main_menu
        show_main_menu()
        return

    if mouse.left:
        shoot()

    # ОБНОВЛЕНИЕ ЗВЕЗД (ЗАМЕДЛЕНО)
    for star in stars:
        # Было 30, стало 8 - очень медленный полет звезд
        star.z -= 8 * time.dt
        if star.z < 1:
            star.z = random.uniform(50, 70)
            star.x = random.uniform(-15, 15)
            star.y = random.uniform(-8, 8)

    # Обновление пуль
    for i in range(len(bullets) - 1, -1, -1):
        b = bullets[i]
        speed = 5 * time.dt
        b.y += speed
        if hasattr(b, 'glow'):
            b.glow.y += speed

        if b.y > 1.5:
            destroy(b)
            if hasattr(b, 'glow'):
                destroy(b.glow)
            bullets.pop(i)

    # Обновление врагов
    update_enemies(bullets)

    # Управление кораблем
    if player_entity:
        target_x = player_entity.x
        target_x = mouse.x * 0.8

        speed = 10 * time.dt
        if held_keys['arrow_right'] or held_keys['d']:
            target_x += speed
        if held_keys['arrow_left'] or held_keys['a']:
            target_x -= speed

        target_x = clamp(target_x, -0.85, 0.85)

        player_entity.x = lerp(player_entity.x, target_x, 10 * time.dt)

        tilt = (target_x - player_entity.x) * -20
        player_entity.rotation_z = tilt

        player_entity.y = -0.25 + math.sin(time.time() * 3) * 0.015
def stop_game():
    global game_active
    print("=== ОСТАНОВКА ИГРЫ ===")
    game_active = False
    game_scene.enabled = False
    if player_entity:
        destroy(player_entity)
    for b in bullets:
        destroy(b)
        if hasattr(b, 'glow'):
            destroy(b.glow)
    bullets.clear()

    clear_enemies()

print("Игра запускается...")
app.run()

from ursina import *
import random
import math
import time

game_active = False
player_entity = None
stars = []

game_scene = Entity(enabled=False)


def create_stars():
    stars.clear()
    for i in range(150):
        star = Entity(
            model='quad',
            color=color.rgba(255, 255, 255, random.randint(100, 255)),
            scale=0.05 + random.random() * 0.1,
            position=(
                random.uniform(-10, 10),
                random.uniform(-6, 6),
                random.uniform(5, 50)
            ),
            parent=game_scene
        )
        stars.append(star)


def get_player_texture_path():
    try:
        from shop import get_equipped_ship, get_equipped_skin, skins_catalog, ships_catalog

        equipped_skin_id = get_equipped_skin()
        skin_data = next((item for item in skins_catalog if item['id'] == equipped_skin_id), None)

        if skin_data and 'image' in skin_data:
            return skin_data['image']

        equipped_ship_id = get_equipped_ship()
        ship_data = next((item for item in ships_catalog if item['id'] == equipped_ship_id), None)

        if ship_data and 'image' in ship_data:
            return ship_data['image']

    except Exception as e:
        print(f"Ошибка получения текстуры: {e}")

    return 'assets/ships/playerShip1_orange.png'


def start_game():
    global game_active, player_entity

    print("=== ЗАПУСК ИГРЫ ===")
    game_active = True

    game_scene.enabled = True

    if not stars:
        create_stars()
    else:
        for star in stars:
            star.enabled = True

    texture_path = get_player_texture_path()
    print(f"Загрузка корабля игрока: {texture_path}")
    if player_entity:
        player_entity.destroy()
    player_entity = Sprite(
        texture=texture_path,
        position=(0.1, -0.25),
        scale=0.15,
        parent=camera.ui,
        z=10
    )
    player_entity.origin_x = 0.5
    player_entity.origin_y = 0.5
    print("Игрок создан и готов к полету!")
def update_game_logic():
    if not game_active:
        return
    for star in stars:
        star.z -= 30 * time.dt
        if star.z < 1:
            star.z = random.uniform(40, 60)
            star.x = random.uniform(-10, 10)
            star.y = random.uniform(-6, 6)
    if player_entity:
        target_x = player_entity.x
        if held_keys['mouse left'] or True:
            target_x = mouse.x * 0.8
        speed = 10 * time.dt
        if held_keys['arrow_right'] or held_keys['d']:
            target_x += speed
        if held_keys['arrow_left'] or held_keys['a']:
            target_x -= speed
        target_x = clamp(target_x, -0.85, 0.85)
        player_entity.x = lerp(player_entity.x, target_x, 10 * time.dt)
        tilt = (target_x - player_entity.x) * -20
        player_entity.rotation_z = tilt
        player_entity.y = -0.25 + math.sin(time.time() * 3) * 0.015
def stop_game():
    global game_active
    print("=== ОСТАНОВКА ИГРЫ ===")
    game_active = False
    game_scene.enabled = False
    if player_entity:
        player_entity.enabled = False
