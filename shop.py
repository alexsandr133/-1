from ursina import *
import json
import os
from datetime import datetime, timedelta

from main_menu import show_main_menu_external

current_language = 'RU'
player_data = {
    'current_points': 1000,
    'total_points': 1000,
    'inventory': ['ship_01', 'skin_01'],
    'equipped_ship': 'ship_01',
    'equipped_skin': 'skin_01',
    'level': 1,
    'last_login': None,
    'login_streak': 0,
    'daily_bonus_collected': False
}

SHOP_SAVE_FILE = 'shop_save.json'

ships_catalog = [
    {'id': 'ship_01', 'name': 'ИСТРЕБИТЕЛЬ', 'price': 0, 'level_required': 1,
     'image': 'assets/ships/playerShip1_orange.png', 'purchased': True, 'speed': 10, 'health': 100},
    {'id': 'ship_02', 'name': 'КРЕЙСЕР', 'price': 500, 'level_required': 3,
     'image': 'assets/ships/playerShip2_orange.png', 'purchased': False, 'speed': 8, 'health': 200},
    {'id': 'ship_03', 'name': 'ДРЕДНОУТ', 'price': 1500, 'level_required': 5,
     'image': 'assets/ships/playerShip3_orange.png', 'purchased': False, 'speed': 6, 'health': 350},
    {'id': 'ship_04', 'name': 'ТИТАН', 'price': 3000, 'level_required': 10,
     'image': 'assets/ships/playerShip1_blue.png', 'purchased': False, 'speed': 5, 'health': 500}
]

skins_catalog = [
    {'id': 'skin_01', 'name': 'СТАНДАРТ', 'price': 0, 'level_required': 1,
     'image': 'assets/skins/playerShip1_orange.png', 'purchased': True},
    {'id': 'skin_02', 'name': 'КРАСНЫЙ', 'price': 200, 'level_required': 2, 'image': 'assets/skins/playerShip1_red.png',
     'purchased': False},
    {'id': 'skin_03', 'name': 'СИНИЙ', 'price': 200, 'level_required': 2, 'image': 'assets/skins/playerShip1_blue.png',
     'purchased': False},
    {'id': 'skin_04', 'name': 'ЗЕЛЁНЫЙ', 'price': 1000, 'level_required': 5,
     'image': 'assets/skins/playerShip1_green.png', 'purchased': False},
    {'id': 'skin_05', 'name': 'ГОЛУБОЙ', 'price': 2000, 'level_required': 8,
     'image': 'assets/skins/playerShip2_blue.png', 'purchased': False}
]

daily_bonuses = [
    {'day': 1, 'points': 100, 'name': 'Бонус дня 1'},
    {'day': 2, 'points': 150, 'name': 'Бонус дня 2'},
    {'day': 3, 'points': 200, 'name': 'Бонус дня 3'},
    {'day': 4, 'points': 250, 'name': 'Бонус дня 4'},
    {'day': 5, 'points': 300, 'name': 'Бонус дня 5'},
    {'day': 6, 'points': 400, 'name': 'Бонус дня 6'},
    {'day': 7, 'points': 500, 'name': 'Бонус дня 7'}
]

shop_title = Text(text='МАГАЗИН', origin=(0, 0), y=0.45, x=0, scale=2, color=color.cyan, parent=camera.ui,
                  enabled=False)
balance_text = Text(text='Очки: 1000', origin=(0, 0), y=0.38, x=0, scale=1.5, color=color.yellow, parent=camera.ui,
                    enabled=False)
level_text = Text(text='Уровень: 1', origin=(0, 0), y=0.34, x=0, scale=1.3, color=color.orange, parent=camera.ui,
                  enabled=False)

tab_ships = Button(text='КОРАБЛИ', color=color.rgb(0, 150, 200), scale=(0.12, 0.04), y=0.28, x=-0.08, parent=camera.ui,
                   enabled=False)
tab_ships.text_color = color.white
tab_ships.text_scale = 1.2

tab_skins = Button(text='СКИНЫ', color=color.rgb(200, 150, 0), scale=(0.12, 0.04), y=0.28, x=0.08, parent=camera.ui,
                   enabled=False)
tab_skins.text_color = color.white
tab_skins.text_scale = 1.2

# КАРТИНКА ТОВАРА
item_image = Entity(model='quad', texture=None, color=color.white, scale=(0.3, 0.3), y=0.05, x=0, parent=camera.ui,
                    enabled=False)

item_name = Text(text='', origin=(0, 0), y=-0.15, x=0, scale=2, color=color.white, parent=camera.ui, enabled=False)
item_price = Text(text='', origin=(0, 0), y=-0.21, x=0, scale=1.6, color=color.yellow, parent=camera.ui, enabled=False)
item_level = Text(text='', origin=(0, 0), y=-0.26, x=0, scale=1.2, color=color.orange, parent=camera.ui, enabled=False)
item_stats = Text(text='', origin=(0, 0), y=-0.31, x=0, scale=1.2, color=color.gray, parent=camera.ui, enabled=False)

btn_buy = Button(text='КУПИТЬ', color=color.rgb(0, 180, 0), scale=(0.20, 0.07), y=-0.38, x=-0.13, parent=camera.ui,
                 enabled=False)
btn_buy.text_color = color.white
btn_buy.text_scale = 2

btn_equip = Button(text='ВЫБРАТЬ', color=color.rgb(0, 100, 180), scale=(0.20, 0.07), y=-0.38, x=0.13, parent=camera.ui,
                   enabled=False)
btn_equip.text_color = color.white
btn_equip.text_scale = 2

btn_left = Button(text='[', color=color.rgb(80, 80, 80), scale=(0.10, 0.10), y=0.05, x=-0.35, parent=camera.ui,
                  enabled=False)
btn_left.text_color = color.white
btn_left.text_scale = 5

btn_right = Button(text=']', color=color.rgb(80, 80, 80), scale=(0.10, 0.10), y=0.05, x=0.35, parent=camera.ui,
                   enabled=False)
btn_right.text_color = color.white
btn_right.text_scale = 5

btn_back = Button(text='НАЗАД', color=color.rgb(180, 0, 0), scale=(0.20, 0.07), y=-0.45, x=0, parent=camera.ui,
                  enabled=False)
btn_back.text_color = color.white
btn_back.text_scale = 2

current_category = 'ships'
current_index = 0
selected_item = None

shop_elements = [shop_title, balance_text, level_text, tab_ships, tab_skins, item_image, item_name, item_price,
                 item_level, item_stats, btn_buy, btn_equip, btn_left, btn_right, btn_back]


def load_player_data():
    global player_data
    if os.path.exists(SHOP_SAVE_FILE):
        try:
            with open(SHOP_SAVE_FILE, 'r', encoding='utf-8') as f:
                loaded_data = json.load(f)
                player_data.update(loaded_data)
        except:
            pass
    else:
        save_player_data()


def save_player_data():
    with open(SHOP_SAVE_FILE, 'w', encoding='utf-8') as f:
        json.dump(player_data, f, ensure_ascii=False, indent=4)


def check_daily_login():
    last_login = player_data.get('last_login', None)
    if last_login is None:
        player_data['login_streak'] = 1
        player_data['daily_bonus_collected'] = False
    else:
        last_date = datetime.fromisoformat(last_login).date()
        days_diff = (datetime.now().date() - last_date).days
        if days_diff == 0:
            player_data['daily_bonus_collected'] = True
        elif days_diff == 1:
            player_data['login_streak'] = min(player_data['login_streak'] + 1, 7)
            player_data['daily_bonus_collected'] = False
        else:
            player_data['login_streak'] = 1
            player_data['daily_bonus_collected'] = False
    player_data['last_login'] = datetime.now().isoformat()
    save_player_data()


def get_current_catalog():
    if current_category == 'ships':
        return ships_catalog
    else:
        return skins_catalog


def check_level_requirement(item):
    return player_data['level'] >= item['level_required']


def update_balance_display():
    balance_text.text = f'Очки: {player_data["current_points"]}'
    level_text.text = f'Уровень: {player_data["level"]}'


def update_item_display():
    global selected_item
    catalog = get_current_catalog()
    selected_item = catalog[current_index]

    item_name.text = selected_item['name']
    item_price.text = f'Цена: {selected_item["price"]}'

    is_purchased = selected_item['purchased'] or selected_item['id'] in player_data['inventory']
    image_path = selected_item.get('image', '')

    # Сброс текстуры
    item_image.texture = None

    if is_purchased and image_path:
        # ПРЯМАЯ ЗАГРУЗКА ТЕКСТУРЫ
        item_image.texture = image_path
        # ВАЖНО: цвет должен быть белым для отображения оригинальных цветов картинки
        item_image.color = color.white

    # Статистика
    if check_level_requirement(selected_item):
        item_level.text = f'Уровень: {selected_item["level_required"]} OK'
        item_level.color = color.green
    else:
        item_level.text = f'Нужен уровень: {selected_item["level_required"]}'
        item_level.color = color.red

    if current_category == 'ships':
        item_stats.text = f'Скорость: {selected_item["speed"]} | Здоровье: {selected_item["health"]}'
    else:
        item_stats.text = ''

    # КНОПКИ
    btn_buy.enabled = True
    btn_buy.visible = True
    btn_equip.enabled = False

    if is_purchased:
        btn_buy.text = 'КУПЛЕНО'
        btn_buy.color = color.rgb(100, 100, 100)
        btn_buy.enabled = False

        btn_equip.enabled = True
        btn_equip.text = 'ВЫБРАТЬ'
        btn_equip.color = color.rgb(0, 100, 180)

        equipped_key = f'equipped_{current_category[:-1]}'
        if selected_item['id'] == player_data.get(equipped_key, ''):
            btn_equip.text = 'ВЫБРАНО'
            btn_equip.color = color.rgb(100, 100, 100)
            btn_equip.enabled = False
    else:
        if check_level_requirement(selected_item):
            btn_buy.text = 'КУПИТЬ'
            btn_buy.color = color.rgb(0, 180, 0)
            btn_buy.enabled = True
        else:
            btn_buy.text = 'ЗАБЛОКИРОВАНО'
            btn_buy.color = color.rgb(180, 0, 0)
            btn_buy.enabled = False

    update_balance_display()


def show_next_item():
    global current_index
    catalog = get_current_catalog()
    current_index = (current_index + 1) % len(catalog)
    update_item_display()


def show_prev_item():
    global current_index
    catalog = get_current_catalog()
    current_index = (current_index - 1) % len(catalog)
    update_item_display()


def switch_to_ships():
    global current_category, current_index
    current_category = 'ships'
    current_index = 0
    tab_ships.color = color.rgb(0, 150, 200)
    tab_skins.color = color.rgba(200, 150, 0, 50)
    update_item_display()


def switch_to_skins():
    global current_category, current_index
    current_category = 'skins'
    current_index = 0
    tab_ships.color = color.rgba(0, 150, 200, 50)
    tab_skins.color = color.rgb(200, 150, 0)
    update_item_display()


def purchase_item():
    global selected_item
    if selected_item is None: return
    if selected_item['purchased'] or selected_item['id'] in player_data['inventory']: return
    if not check_level_requirement(selected_item): return
    if player_data['current_points'] >= selected_item['price']:
        player_data['current_points'] -= selected_item['price']
        player_data['inventory'].append(selected_item['id'])
        selected_item['purchased'] = True
        save_player_data()
        update_item_display()


def equip_item():
    global selected_item
    if selected_item is None: return
    if selected_item['id'] not in player_data['inventory'] and not selected_item['purchased']: return
    equip_key = f'equipped_{current_category[:-1]}'
    player_data[equip_key] = selected_item['id']
    save_player_data()
    update_item_display()


def show_shop():
    load_player_data()
    check_daily_login()
    for element in shop_elements:
        element.enabled = True
    current_index = 0
    update_item_display()


def hide_shop():
    for element in shop_elements:
        element.enabled = False


def back_to_menu():
    hide_shop()
    show_main_menu_external()


btn_left.on_click = show_prev_item
btn_right.on_click = show_next_item
tab_ships.on_click = switch_to_ships
tab_skins.on_click = switch_to_skins
btn_buy.on_click = purchase_item
btn_equip.on_click = equip_item
btn_back.on_click = back_to_menu


def add_points(points):
    player_data['current_points'] += points
    player_data['total_points'] += points
    save_player_data()


def get_equipped_ship():
    return player_data.get('equipped_ship', 'ship_01')


def get_equipped_skin():
    return player_data.get('equipped_skin', 'skin_01')


def get_player_level():
    return player_data.get('level', 1)


def get_player_points():
    return player_data.get('current_points', 0)


def increase_level():
    player_data['level'] += 1
    save_player_data()


def can_collect_daily_bonus():
    return not player_data['daily_bonus_collected']


def get_daily_bonus_amount():
    bonus_index = (player_data['login_streak'] - 1) % 7
    return daily_bonuses[bonus_index]['points']


def collect_daily_bonus():
    global player_data
    if player_data['daily_bonus_collected']: return
    bonus_index = (player_data['login_streak'] - 1) % 7
    bonus = daily_bonuses[bonus_index]
    player_data['current_points'] += bonus['points']
    player_data['total_points'] += bonus['points']
    player_data['daily_bonus_collected'] = True
    save_player_data()
