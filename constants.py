# Константный модуль: словари и настройки интерфейса

# Словари-константы (данные и стили)
WORD_BANK = {
    'Быт и природа': ['игра', 'весна', 'дом', 'мост', 'сон', 'кот', 'рак', 'лук', 'мак', 'рис'],
    'Еда': ['фрукт', 'огурец', 'помидор', 'арбуз', 'слива', 'тыква'],
    'Технологии': ['алгоритм', 'программа', 'машина', 'интерфейс', 'компьютер', 'синхронизация', 'автоматизация'],
    'Образование и профессии': ['университет', 'архитектор', 'преподаватель', 'интеллектуал', 'пользователь', 'картина']
}

FONT = {
    'title': ('Comic Sans MS', 50, 'bold'),
    'subtitle': ('Comic Sans MS', 18, 'bold'),
    'btn': ('Comic Sans MS', 16, 'bold'),
    'menu_btn': ('Comic Sans MS', 18, 'bold'),
    'stats': ('Comic Sans MS', 14),
    'header': ('Comic Sans MS', 40, 'bold'),
    'label': ('Comic Sans MS', 20),
    'hint': ('Comic Sans MS', 18),
    'used': ('Comic Sans MS', 16),
    'entry': ('Comic Sans MS', 28, 'bold'),
    'word': ('Comic Sans MS', 36, 'bold'),
    'dialog_title': ('Comic Sans MS', 20, 'bold'),
    'dialog_msg': ('Comic Sans MS', 15),
    'dialog_btn': ('Comic Sans MS', 14, 'bold'),
    'token': ('Comic Sans MS', 26, 'bold'),
    'stats_small': ('Comic Sans MS', 14)
}

COLOR = {
    'bg_main': '#FFFFFF',
    'bg_content': '#FFFFFF',
    'bg_card': '#FFFFFF',
    'primary': '#191970',
    'secondary': '#22223b',
    'hint_title': '#14213d',
    'hint_token_active': '#ffd166',
    'hint_token_dead': '#adb5bd',
    'btn_hint': '#ffb703',
    'btn_guess': '#87CEEB',
    'used_letters': '#d00000',
    'info': '#3a5a40',
    'hint': '#495057',
    'word': '#7209b7',
    'stats': '#1d3557',
    'option_active': '#87CEEB',
    'option_inactive': '#f8f9fa',
    'btn_border': '#5F9EA0',
    'option_border_active': '#1d3557',
    'option_border_inactive': '#94a8c6',
    'btn_menu': '#87CEEB'
}

HUMAN = {
    'skin': '#ffdbac',
    'cheek': '#ffc9c9',
    'outline': '#22223b',
    'rope': '#b08968',
    'black': '#000000'
}

DIALOG_STYLES = {
    'info': {'bg': '#f0f4ff', 'fg': '#14213d', 'accent': '#4dabf7', 'icon': 'ℹ️', 'border': '#cdd6f6'},
    'success': {'bg': '#ecfdf5', 'fg': '#065f46', 'accent': '#2ec4b6', 'icon': '✨', 'border': '#b2f2bb'},
    'warning': {'bg': '#fff7ed', 'fg': '#9a3412', 'accent': '#ffb703', 'icon': '⚠️', 'border': '#ffd7a3'},
    'error': {'bg': '#fef2f2', 'fg': '#b91c1c', 'accent': '#ef476f', 'icon': '☠️', 'border': '#fecdd3'}
}

# Словарь уровней также является словарём-константой
LEVELS = {'Легкий': range(3, 6), 'Средний': range(6, 9), 'Сложный': range(9, 100)}
