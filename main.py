from ursina import *
import time
import random

app = Ursina()

window.icon = ''
window.title = 'SPACE CLEANER: EVOLUTION'
window.color = color.black
window.show_ursina_logo = False
window.fullscreen = True
window.borderless = True
current_scene = 'loading'
loading_progress = 0
stars = []
for i in range(200):
    star = Entity(
        model='quad',
        color=color.rgba(255, 255, 255, random.randint(100, 255)),
        scale=0.05,
        position=(
            random.uniform(-10, 10),
            random.uniform(-6, 6),
            random.uniform(10, 50)
        ),
        parent=scene  # ✅ 3D пространство
    )
    stars.append(star)
loading_text = Text(
    text='Загрузка...',
    origin=(0, 0),
    y=0.35,
    scale=2,
    color=color.white,
    parent=camera.ui,  # ✅ 2D интерфейс
    enabled=True
)

loading_bar_bg = Entity(
    model='quad',
    color=color.rgb(40, 40, 40),
    scale=(0.4, 0.03),
    y=-0.20,
    parent=camera.ui,
    enabled=True
)

loading_bar = Entity(
    model='quad',
    color=color.lime,
    scale=(0, 0.03),
    y=-0.20,
    z=0.01,
    parent=camera.ui,
    enabled=True
)

loading_percent = Text(
    text='0%',
    origin=(0, 0),
    y=-0.28,
    scale=2,
    color=color.yellow,
    parent=camera.ui,
    enabled=True
)

loading_elements = [
    loading_text,
    loading_bar_bg,
    loading_bar,
    loading_percent
]

from main_menu import show_main_menu, hide_main_menu
from settings import show_settings, hide_settings


def hide_loading_screen():
    for element in loading_elements:
        element.enabled = False


def animate_stars():
    """Анимация звёзд (полёт через космос)"""
    for star in stars:
        star.z -= 10 * time.dt  # Звезды летят на камеру
        if star.z < 1:  # Когда звезда слишком близко
            star.z = 50  # Возвращаем назад
            star.x = random.uniform(-10, 10)
            star.y = random.uniform(-6, 6)


def show_menu():
    global current_scene
    print("✅ Переход в меню...")
    current_scene = 'menu'
    hide_loading_screen()
    show_main_menu()
    print("✅ Меню показано")
def update():
    global loading_progress, current_scene

    if current_scene == 'loading':
        animate_stars()  # ✅ Анимация звёзд

        loading_progress += time.dt * 20

        if loading_progress > 100:
            loading_progress = 100

        loading_bar.scale_x = (loading_progress / 100) * 0.4
        loading_percent.text = f'{int(loading_progress)}%'

        if loading_progress >= 100:
            time.sleep(0.5)
            show_menu()


print("🚀 Игра запускается...")
app.run()
from ursina import *
import time
import random

# Создаем приложение
app = Ursina()

window.icon = ''
window.title = 'SPACE CLEANER: EVOLUTION'
window.color = color.black
window.show_ursina_logo = False
window.fullscreen = True
window.borderless = True

current_scene = 'loading'
loading_progress = 0

# Звезды
stars = []
for i in range(200):
    star = Entity(
        model='quad',
        color=color.rgba(255, 255, 255, random.randint(100, 255)),
        scale=0.05,
        position=(
            random.uniform(-10, 10),
            random.uniform(-6, 6),
            random.uniform(10, 50)
        ),
        parent=scene
    )
    stars.append(star)

# Элементы загрузки
loading_text = Text(text='Загрузка...', origin=(0, 0), y=0.35, scale=2, color=color.white, parent=camera.ui,
                    enabled=True)
loading_bar_bg = Entity(model='quad', color=color.rgb(40, 40, 40), scale=(0.4, 0.03), y=-0.20, parent=camera.ui,
                        enabled=True)
loading_bar = Entity(model='quad', color=color.lime, scale=(0, 0.03), y=-0.20, z=0.01, parent=camera.ui, enabled=True)
loading_percent = Text(text='0%', origin=(0, 0), y=-0.28, scale=2, color=color.yellow, parent=camera.ui, enabled=True)

loading_elements = [loading_text, loading_bar_bg, loading_bar, loading_percent]


def hide_loading_screen():
    for element in loading_elements:
        element.enabled = False


def show_menu():
    global current_scene
    print("Переход в меню...")
    current_scene = 'menu'
    hide_loading_screen()

    # Импортируем функцию показа меню ВНУТРИ функции, чтобы избежать проблем
    from main_menu import show_main_menu
    show_main_menu()

    print("Меню показано")


def update():
    global loading_progress, current_scene

    if current_scene == 'loading':
        # Анимация звезд
        for star in stars:
            star.z -= 10 * time.dt
            if star.z < 1:
                star.z = 50
                star.x = random.uniform(-10, 10)
                star.y = random.uniform(-6, 6)

        # Прогресс загрузки
        loading_progress += time.dt * 20

        if loading_progress > 100:
            loading_progress = 100

        loading_bar.scale_x = (loading_progress / 100) * 0.4
        loading_percent.text = f'{int(loading_progress)}%'

        # Переход в меню после загрузки
        if loading_progress >= 100:
            time.sleep(0.5)
            show_menu()
print("Игра запускается...")
# Запускаем приложение в самом конце
app.run()()
from ursina import *
import time
import random

# Создаем приложение
app = Ursina()

# Настройки окна
window.icon = ''
window.title = 'SPACE CLEANER: EVOLUTION'
window.color = color.black
window.show_ursina_logo = False
window.fullscreen = True
window.borderless = True

# Переменные состояния
current_scene = 'loading'
loading_progress = 0

# --- ЗВЕЗДЫ ДЛЯ ФОНА (ЗАГРУЗКА И МЕНЮ) ---
stars = []
for i in range(200):
    star = Entity(
        model='quad',
        color=color.rgba(255, 255, 255, random.randint(100, 255)),
        scale=0.05,
        position=(
            random.uniform(-10, 10),
            random.uniform(-6, 6),
            random.uniform(10, 50)
        ),
        parent=scene
    )
    stars.append(star)

# --- ЭЛЕМЕНТЫ ЭКРАНА ЗАГРУЗКИ ---
loading_text = Text(text='Загрузка...', origin=(0, 0), y=0.35, scale=2, color=color.white, parent=camera.ui,
                    enabled=True)
loading_bar_bg = Entity(model='quad', color=color.rgb(40, 40, 40), scale=(0.4, 0.03), y=-0.20, parent=camera.ui,
                        enabled=True)
loading_bar = Entity(model='quad', color=color.lime, scale=(0, 0.03), y=-0.20, z=0.01, parent=camera.ui, enabled=True)
loading_percent = Text(text='0%', origin=(0, 0), y=-0.28, scale=2, color=color.yellow, parent=camera.ui, enabled=True)

loading_elements = [loading_text, loading_bar_bg, loading_bar, loading_percent]


def hide_loading_screen():
    for element in loading_elements:
        element.enabled = False


def show_menu():
    global current_scene
    print("Переход в меню...")
    current_scene = 'menu'
    hide_loading_screen()

    # Показываем главное меню
    from main_menu import show_main_menu
    show_main_menu()
    print("Меню показано")


def update():
    global loading_progress, current_scene

    # 1. Логика экрана загрузки
    if current_scene == 'loading':
        # Двигаем звезды фона
        for star in stars:
            star.z -= 10 * time.dt
            if star.z < 1:
                star.z = 50
                star.x = random.uniform(-10, 10)
                star.y = random.uniform(-6, 6)

        # Прогресс бар
        loading_progress += time.dt * 20
        if loading_progress > 100:
            loading_progress = 100

        loading_bar.scale_x = (loading_progress / 100) * 0.4
        loading_percent.text = f'{int(loading_progress)}%'

        # Переход в меню после загрузки
        if loading_progress >= 100:
            time.sleep(0.5)
            show_menu()

    # 2. Логика ИГРЫ (запускается всегда, если игра активна внутри game.py)
    # Импортируем функцию обновления игры и вызываем её
    try:
        from game import update_game_logic
        update_game_logic()
    except ImportError:
        pass  # Если файл game.py еще не создан или ошибка импорта, игнорируем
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
from ursina import *
import time
import random

# Создаем приложение
app = Ursina()

# Настройки окна
window.icon = ''
window.title = 'SPACE CLEANER: EVOLUTION'
window.color = color.black
window.show_ursina_logo = False
window.fullscreen = True
window.borderless = True

# Переменные состояния
current_scene = 'loading'
loading_progress = 0

# --- ЗВЕЗДЫ ДЛЯ ФОНА (ЗАГРУЗКА И МЕНЮ) ---
stars = []
for i in range(200):
    star = Entity(
        model='quad',
        color=color.rgba(255, 255, 255, random.randint(100, 255)),
        scale=0.05,
        position=(
            random.uniform(-10, 10),
            random.uniform(-6, 6),
            random.uniform(10, 50)
        ),
        parent=scene
    )
    stars.append(star)

# --- ЭЛЕМЕНТЫ ЭКРАНА ЗАГРУЗКИ ---
loading_text = Text(text='Загрузка...', origin=(0, 0), y=0.35, scale=2, color=color.white, parent=camera.ui,
                    enabled=True)
loading_bar_bg = Entity(model='quad', color=color.rgb(40, 40, 40), scale=(0.4, 0.03), y=-0.20, parent=camera.ui,
                        enabled=True)
loading_bar = Entity(model='quad', color=color.lime, scale=(0, 0.03), y=-0.20, z=0.01, parent=camera.ui, enabled=True)
loading_percent = Text(text='0%', origin=(0, 0), y=-0.28, scale=2, color=color.yellow, parent=camera.ui, enabled=True)

loading_elements = [loading_text, loading_bar_bg, loading_bar, loading_percent]


def hide_loading_screen():
    for element in loading_elements:
        element.enabled = False


def show_menu():
    global current_scene
    print("Переход в меню...")
    current_scene = 'menu'
    hide_loading_screen()

    # Показываем главное меню
    from main_menu import show_main_menu
    show_main_menu()
    print("Меню показано")


def update():
    global loading_progress, current_scene

    # 1. Логика экрана загрузки
    if current_scene == 'loading':
        # Двигаем звезды фона
        for star in stars:
            star.z -= 10 * time.dt
            if star.z < 1:
                star.z = 50
                star.x = random.uniform(-10, 10)
                star.y = random.uniform(-6, 6)

        # Прогресс бар
        loading_progress += time.dt * 20
        if loading_progress > 100:
            loading_progress = 100

        loading_bar.scale_x = (loading_progress / 100) * 0.4
        loading_percent.text = f'{int(loading_progress)}%'

        # Переход в меню после загрузки
        if loading_progress >= 100:
            time.sleep(0.5)
            show_menu()

    # 2. Логика ИГРЫ (запускается всегда, если игра активна внутри game.py)
    # Импортируем функцию обновления игры и вызываем её
    try:
        from game import update_game_logic
        update_game_logic()
    except ImportError:
        pass  # Если файл game.py еще не создан или ошибка импорта, игнорируем

