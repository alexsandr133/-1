from ursina import *

# Глобальная переменная языка
current_language = 'RU'

languages = {
    'RU': 'РУССКИЙ',
    'EN': 'ENGLISH',
    'ES': 'ESPAÑOL',
    'DE': 'DEUTSCH',
    'FR': 'FRANÇAIS'
}

translations = {
    'RU': {
        'title': 'НАСТРОЙКИ',
        'language': 'Язык',
        'volume': 'Громкость',
        'quality': 'Качество',
        'change_lang': 'СМЕНИТЬ ЯЗЫК',
        'change_vol': 'ИЗМЕНИТЬ',
        'change_qual': 'СМЕНИТЬ КАЧЕСТВО',
        'back': 'НАЗАД',
        'low': 'НИЗКОЕ',
        'medium': 'СРЕДНЕЕ',
        'high': 'ВЫСОКОЕ'
    },
    'EN': {
        'title': 'SETTINGS',
        'language': 'Language',
        'volume': 'Volume',
        'quality': 'Quality',
        'change_lang': 'CHANGE LANGUAGE',
        'change_vol': 'CHANGE',
        'change_qual': 'CHANGE QUALITY',
        'back': 'BACK',
        'low': 'LOW',
        'medium': 'MEDIUM',
        'high': 'HIGH'
    },
    'ES': {
        'title': 'AJUSTES',
        'language': 'Idioma',
        'volume': 'Volumen',
        'quality': 'Calidad',
        'change_lang': 'CAMBIAR IDIOMA',
        'change_vol': 'CAMBIAR',
        'change_qual': 'CAMBIAR CALIDAD',
        'back': 'ATRÁS',
        'low': 'BAJO',
        'medium': 'MEDIO',
        'high': 'ALTO'
    },
    'DE': {
        'title': 'EINSTELLUNGEN',
        'language': 'Sprache',
        'volume': 'Lautstärke',
        'quality': 'Qualität',
        'change_lang': 'SPRACHE ÄNDERN',
        'change_vol': 'ÄNDERN',
        'change_qual': 'QUALITÄT ÄNDERN',
        'back': 'ZURÜCK',
        'low': 'NIEDRIG',
        'medium': 'MITTEL',
        'high': 'HOCH'
    },
    'FR': {
        'title': 'PARAMÈTRES',
        'language': 'Langue',
        'volume': 'Volume',
        'quality': 'Qualité',
        'change_lang': 'CHANGER LANGUE',
        'change_vol': 'CHANGER',
        'change_qual': 'CHANGER QUALITÉ',
        'back': 'RETOUR',
        'low': 'FAIBLE',
        'medium': 'MOYEN',
        'high': 'ÉLEVÉ'
    }
}

settings_title = Text(text='НАСТРОЙКИ', origin=(0, 0), y=0.45, x=0, scale=3, color=color.cyan, parent=camera.ui, enabled=False)
language_text = Text(text='Язык: РУССКИЙ', origin=(0, 0), y=0.30, x=0, scale=2, color=color.white, parent=camera.ui, enabled=False)

btn_language = Button(text='СМЕНИТЬ ЯЗЫК', color=color.rgba(0, 0, 0, 0), scale=(0.25, 0.05), y=0.20, parent=camera.ui, enabled=False)
btn_language.text_color = color.white
btn_language.text_scale = 1.5

volume_text = Text(text='Громкость: 50%', origin=(0, 0), y=0.10, x=0, scale=2, color=color.white, parent=camera.ui, enabled=False)

btn_volume = Button(text='ИЗМЕНИТЬ', color=color.rgba(0, 0, 0, 0), scale=(0.2, 0.05), y=-0.02, parent=camera.ui, enabled=False)
btn_volume.text_color = color.white
btn_volume.text_scale = 1.5

quality_text = Text(text='Качество: ВЫСОКОЕ', origin=(0, 0), y=-0.14, x=0, scale=2, color=color.white, parent=camera.ui, enabled=False)

btn_quality = Button(text='СМЕНИТЬ КАЧЕСТВО', color=color.rgba(0, 0, 0, 0), scale=(0.28, 0.05), y=-0.24, parent=camera.ui, enabled=False)
btn_quality.text_color = color.orange
btn_quality.text_scale = 1.5

btn_back_settings = Button(text='НАЗАД', color=color.rgba(0, 0, 0, 0), scale=(0.2, 0.05), y=-0.38, parent=camera.ui, enabled=False)
btn_back_settings.text_color = color.gray
btn_back_settings.text_scale = 1.5

current_volume = 50
current_quality = 0
quality_names = ['НИЗКОЕ', 'СРЕДНЕЕ', 'ВЫСОКОЕ']

def update_all_texts():
    global current_language
    t = translations[current_language]
    settings_title.text = t['title']
    language_text.text = f"{t['language']}: {languages[current_language]}"
    btn_language.text = t['change_lang']
    volume_text.text = f"{t['volume']}: {current_volume}%"
    btn_volume.text = t['change_vol']
    quality_text.text = f"{t['quality']}: {quality_names[current_quality]}"
    btn_quality.text = t['change_qual']
    btn_back_settings.text = t['back']

def toggle_language():
    global current_language
    lang_list = list(languages.keys())
    current_index = lang_list.index(current_language)
    current_index = (current_index + 1) % len(lang_list)
    current_language = lang_list[current_index]
    update_all_texts()
    # Обновляем главное меню сразу после смены языка
    from main_menu import update_menu_texts
    update_menu_texts()

def change_volume():
    global current_volume
    volumes = [0, 25, 50, 75, 100]
    current_index = volumes.index(current_volume) if current_volume in volumes else 2
    current_index = (current_index + 1) % len(volumes)
    current_volume = volumes[current_index]
    volume_text.text = f"{translations[current_language]['volume']}: {current_volume}%"

def toggle_quality():
    global current_quality
    current_quality = (current_quality + 1) % 3
    quality_text.text = f"{translations[current_language]['quality']}: {quality_names[current_quality]}"

def show_settings():
    settings_title.enabled = True
    language_text.enabled = True
    btn_language.enabled = True
    volume_text.enabled = True
    btn_volume.enabled = True
    quality_text.enabled = True
    btn_quality.enabled = True
    btn_back_settings.enabled = True
    update_all_texts()

def hide_settings():
    settings_title.enabled = False
    language_text.enabled = False
    btn_language.enabled = False
    volume_text.enabled = False
    btn_volume.enabled = False
    quality_text.enabled = False
    btn_quality.enabled = False
    btn_back_settings.enabled = False

def back_to_menu_from_settings():
    hide_settings()
    from main_menu import show_main_menu
    show_main_menu()

btn_language.on_click = toggle_language
btn_volume.on_click = change_volume
btn_quality.on_click = toggle_quality
btn_back_settings.on_click = back_to_menu_from_settings
