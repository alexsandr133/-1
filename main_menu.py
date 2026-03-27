show_main_menu_external =None
from ursina import *
from shop import show_shop, hide_shop, can_collect_daily_bonus, get_daily_bonus_amount, collect_daily_bonus, load_player_data
from settings import current_language

menu_title = Text(text='КОСМИЧЕСКИЙ ОХОТНИК', origin=(0, 0), y=0.40, x=0, scale=3.5, color=color.cyan, parent=camera.ui, enabled=False)
menu_subtitle = Text(text='ЭВОЛЮЦИЯ', origin=(0, 0), y=0.30, x=0, scale=2.5, color=color.orange, parent=camera.ui, enabled=False)

btn_start = Button(text='НАЧАТЬ ИГРУ', color=color.rgba(0, 0, 0, 0), scale=(0.35, 0.08), y=0.15, parent=camera.ui, enabled=False)
btn_start.text_color = color.white
btn_start.text_scale = 3

btn_shop = Button(text='МАГАЗИН', color=color.rgba(0, 0, 0, 0), scale=(0.35, 0.08), y=0.02, parent=camera.ui, enabled=False)
btn_shop.text_color = color.yellow
btn_shop.text_scale = 3

btn_settings_menu = Button(text='НАСТРОЙКИ', color=color.rgba(0, 0, 0, 0), scale=(0.35, 0.08), y=-0.11, parent=camera.ui, enabled=False)
btn_settings_menu.text_color = color.magenta
btn_settings_menu.text_scale = 3

btn_exit = Button(text='ВЫХОД', color=color.rgba(0, 0, 0, 0), scale=(0.35, 0.08), y=-0.24, parent=camera.ui, enabled=False)
btn_exit.text_color = color.red
btn_exit.text_scale = 3

btn_daily_bonus = Button(text='БОНУС', color=color.rgba(255, 140, 0, 255), scale=(0.13, 0.05), y=0.47, x=0.42, parent=camera.ui, enabled=False)
btn_daily_bonus.text_color = color.white
btn_daily_bonus.text_scale = 1.5

bonus_window_parent = Entity(enabled=False, parent=camera.ui)
bonus_window_bg = Entity(model='quad', color=color.rgba(20, 20, 40, 250), scale=(0.45, 0.30), y=0, x=0, parent=bonus_window_parent, enabled=False)
bonus_window_title = Text(text='ЕЖЕДНЕВНЫЙ БОНУС', origin=(0, 0), y=0.10, scale=1.8, color=color.cyan, parent=bonus_window_parent, enabled=False)
bonus_window_amount = Text(text='+100 очков!', origin=(0, 0), y=0, scale=2.5, color=color.lime, parent=bonus_window_parent, enabled=False)
bonus_window_close = Button(text='ЗАБРАТЬ', color=color.rgb(0, 180, 0), scale=(0.18, 0.06), y=-0.12, parent=bonus_window_parent, enabled=False)
bonus_window_close.text_color = color.white
bonus_window_close.text_scale = 1.8

menu_elements = [menu_title, menu_subtitle, btn_start, btn_shop, btn_settings_menu, btn_exit, btn_daily_bonus]
bonus_elements = [bonus_window_bg, bonus_window_title, bonus_window_amount, bonus_window_close]

menu_translations = {
    'RU': {'title': 'КОСМИЧЕСКИЙ ОХОТНИК', 'subtitle': 'ЭВОЛЮЦИЯ', 'start': 'НАЧАТЬ ИГРУ', 'shop': 'МАГАЗИН', 'settings': 'НАСТРОЙКИ', 'exit': 'ВЫХОД'},
    'EN': {'title': 'SPACE HUNTER', 'subtitle': 'EVOLUTION', 'start': 'START GAME', 'shop': 'SHOP', 'settings': 'SETTINGS', 'exit': 'EXIT'},
    'ES': {'title': 'CAZADOR ESPACIAL', 'subtitle': 'EVOLUCIÓN', 'start': 'INICIAR JUEGO', 'shop': 'TIENDA', 'settings': 'AJUSTES', 'exit': 'SALIR'},
    'DE': {'title': 'WELTRAUM JÄGER', 'subtitle': 'EVOLUTION', 'start': 'SPIEL STARTEN', 'shop': 'LADEN', 'settings': 'EINSTELLUNGEN', 'exit': 'BEENDEN'},
    'FR': {'title': 'CHASSEUR SPATIAL', 'subtitle': 'ÉVOLUTION', 'start': 'COMMENCER', 'shop': 'BOUTIQUE', 'settings': 'PARAMÈTRES', 'exit': 'QUITTER'}
}
def update_menu_texts():
    global current_language
    t = menu_translations.get(current_language, menu_translations['RU'])
    menu_title.text = t['title']
    menu_subtitle.text = t['subtitle']
    btn_start.text = t['start']
    btn_shop.text = t['shop']
    btn_settings_menu.text = t['settings']
    btn_exit.text = t['exit']

def show_bonus_window():
    bonus_window_parent.enabled = True
    bonus_window_bg.enabled = True
    bonus_window_title.enabled = True
    bonus_window_amount.enabled = True
    bonus_window_close.enabled = True

def hide_bonus_window():
    bonus_window_parent.enabled = False
    bonus_window_bg.enabled = False
    bonus_window_title.enabled = False
    bonus_window_amount.enabled = False
    bonus_window_close.enabled = False

def on_daily_bonus_click():
    if can_collect_daily_bonus():
        bonus_amount = get_daily_bonus_amount()
        collect_daily_bonus()
        bonus_window_amount.text = f'+{bonus_amount} очков!'
        show_bonus_window()
        update_bonus_button()
    else:
        print("Бонус уже получен сегодня!")

def close_bonus_window():
    hide_bonus_window()

def update_bonus_button():
    if can_collect_daily_bonus():
        btn_daily_bonus.color = color.rgba(255, 140, 0, 255)
        btn_daily_bonus.text = 'БОНУС'
        btn_daily_bonus.text_color = color.white
        btn_daily_bonus.scale = (0.14, 0.055)
    else:
        btn_daily_bonus.color = color.rgba(80, 80, 80, 200)
        btn_daily_bonus.text = 'ПОЛУЧЕНО'
        btn_daily_bonus.text_color = color.gray
        btn_daily_bonus.scale = (0.13, 0.05)

def show_main_menu():
    load_player_data()
    for element in menu_elements:
        element.enabled = True
    from settings import hide_settings
    hide_settings()
    update_menu_texts()
    update_bonus_button()

def hide_main_menu():
    for element in menu_elements:
        element.enabled = False

def start_game_action():
    print("Запуск игры...")
    hide_main_menu()

def open_shop():
    hide_main_menu()
    show_shop()

def open_settings_from_menu():
    hide_main_menu()
    from settings import show_settings
    show_settings()

def exit_game():
    print("Выход из игры...")
    application.quit()

def back_to_menu_from_settings():
    from settings import hide_settings
    hide_settings()
    show_main_menu()

btn_start.on_click = start_game_action
btn_shop.on_click = open_shop
btn_settings_menu.on_click = open_settings_from_menu
btn_exit.on_click = exit_game
btn_daily_bonus.on_click = on_daily_bonus_click
bonus_window_close.on_click = close_bonus_window

import shop
shop.show_main_menu_external = show_main_menu
