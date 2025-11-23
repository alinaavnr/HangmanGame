import json
import random
from pathlib import Path
from constants import WORD_BANK

ALL_WORDS = sorted({w for ws in WORD_BANK.values() for w in ws})
MAX_TRIES = 8
MAX_HINTS = 3

class WordProvider:

    def __init__(self, bank):
        self.bank = bank
        self.mixed = 'Смешанный'

    def categories(self):
        return [self.mixed] + sorted(self.bank.keys())

    def pick(self, category, length_range):
        # Если категория "Смешанный", используем все слова
        if category == self.mixed:
            pool = ALL_WORDS
        else:
            # Иначе используем только слова из выбранной категории
            pool = self.bank.get(category, [])
            if not pool:  # Если категория не найдена, используем все слова
                pool = ALL_WORDS

        # Фильтруем слова по длине
        filtered = [w for w in pool if len(w) in length_range]
        # Если нет слов подходящей длины, используем весь пул категории
        return random.choice(filtered if filtered else pool)

class GameState:
    def __init__(self, max_tries, max_hints):
        self.max_tries = max_tries
        self.max_hints = max_hints
        self.reset()

    def reset(self):
        self.word = ''
        self.guessed = []
        self.used = set()
        self.tries = 0
        self.hints_used = 0

    def start(self, word):
        self.reset()
        self.word = word
        self.guessed = ['_' for _ in word]

    def guess(self, letter):
        if not letter or len(letter) != 1 or not letter.isalpha():
            return 'invalid'
        l = letter
        if l in self.used:
            return 'repeat'
        self.used.add(l)
        if l in self.word:
            for i, ch in enumerate(self.word):
                if ch == l:
                    self.guessed[i] = l
            return 'hit'
        self.tries += 1
        return 'miss'

# Условие: Если количество использованных подсказок меньше максимума и есть скрытые буквы
    def can_hint(self):
        return self.hints_used < self.max_hints and '_' in self.guessed

    def reveal_hint(self):
        if not self.can_hint():
            return None
        # Выбираем случайную скрытую букву
        hidden = sorted({self.word[i] for i, c in enumerate(self.guessed) if c == '_'})
        if not hidden:
            return None
        l = random.choice(hidden)
        for i, ch in enumerate(self.word):
            if ch == l:
                self.guessed[i] = l
        self.hints_used += 1
        self.used.add(l)
        return l

    def remaining_tries(self):
        return max(self.max_tries - self.tries, 0)

    def remaining_hints(self):
        return max(self.max_hints - self.hints_used, 0)

    def is_won(self):
        return '_' not in self.guessed

    def is_lost(self):
        return self.tries >= self.max_tries


class Scoreboard:
    DEFAULT = {
        'games_played': 0,
        'wins': 0,
        'current_streak': 0,
        'best_streak': 0,
        'total_hints_used': 0,
        'last_result': ''
    }

    def __init__(self, path: Path):
        self.path = path
        self.data = dict(self.DEFAULT)
        self.load()

    def load(self):
        if self.path.exists():
            try:
                self.data.update(json.loads(self.path.read_text(encoding='utf-8')))
            except Exception:
                self.data = dict(self.DEFAULT)

    def save(self):
        try:
            self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding='utf-8')
        except Exception:
            pass

    def record(self, result: str, hints_used: int):
        self.data['games_played'] += 1
        if result == 'win':
            self.data['wins'] += 1
            self.data['current_streak'] += 1
            self.data['best_streak'] = max(self.data['best_streak'], self.data['current_streak'])
            self.data['last_result'] = 'Победа'
        else:
            self.data['current_streak'] = 0
            self.data['last_result'] = 'Поражение'
        self.data['total_hints_used'] += hints_used
        self.save()

    def summary(self):
        d = self.data
        if not d['games_played']:
            return 'Пока нет сыгранных партий — пора сыграть!'
        return (
            f"Игр: {d['games_played']} | Побед: {d['wins']} | "
            f"Лучшая серия: {d['best_streak']} | Подсказок: {d['total_hints_used']}\n"
            f"Последний результат: {d['last_result']}"
        )
