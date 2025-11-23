import tkinter as tk
from pathlib import Path

from Game import (
    MAX_TRIES, MAX_HINTS,
    WordProvider, GameState, Scoreboard
)
from constants import WORD_BANK, FONT, COLOR, HUMAN, DIALOG_STYLES, LEVELS

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title('Виселица')
        try:
            self.root.state('zoomed')
        except tk.TclError:
            self.root.geometry('1200x800')

        self.provider = WordProvider(WORD_BANK)
        self.state = GameState(MAX_TRIES, MAX_HINTS)
        # scores.json рядом с этим файлом фронтенда
        self.board = Scoreboard(Path(__file__).with_name('scores.json'))

        self.level = 'Средний'
        self.category = self.provider.categories()[0]

        self.hints_frame = None
        self.hints_counter_label = None

        self.lbl_info = None
        self.lbl_hint = None
        self.lbl_used = None
        self.lbl_stats = None

        self.menu()

    def make_label(self, parent, text='', font_key='label', **kwargs):
        return tk.Label(parent, text=text, font=FONT[font_key], **kwargs)

    def make_button(self, parent, text, command, font_key='btn', border_color=None, **kwargs):
        if 'borderwidth' not in kwargs:
            kwargs['borderwidth'] = 3
        if 'relief' not in kwargs:
            kwargs['relief'] = 'ridge'
        btn = tk.Button(parent, text=text, command=command, font=FONT[font_key], **kwargs)
        color = border_color or COLOR['btn_border']
        btn.configure(highlightthickness=0, highlightbackground=color, highlightcolor=color)
        if not btn.cget('activebackground'):
            btn.configure(activebackground=btn.cget('bg'))
        return btn

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def menu(self):
        self.clear()
        f = tk.Frame(self.root, bg=COLOR['bg_main']); f.pack(expand=True, fill='both')
        self.make_label(f, 'ВИСЕЛИЦА', 'title', bg=COLOR['bg_main'], fg=COLOR['secondary']).pack(pady=30)

        # Сохраняем ссылки на кнопки для обновления без перерисовки
        self.level_buttons = {}
        self.category_buttons = {}

        def build_options(title, items, selected, on_select, pad=8, button_dict=None):
            self.make_label(f, title, 'subtitle', bg=COLOR['bg_main'], fg='#191970').pack(pady=10)
            row = tk.Frame(f, bg=COLOR['bg_main']); row.pack()
            for item in items:
                color = COLOR['option_active'] if selected == item else COLOR['option_inactive']
                border = COLOR['option_border_active'] if selected == item else COLOR['option_border_inactive']
                btn = self.make_button(row, item, lambda val=item: on_select(val), font_key='btn',
                                  bg=color, border_color=border)
                btn.pack(side='left', padx=pad)
                if button_dict is not None:
                    button_dict[item] = btn

        build_options('Выбери уровень сложности:', LEVELS, self.level, self.choose_level, button_dict=self.level_buttons)
        build_options('Выбери категорию слов:', self.provider.categories(), self.category, self.choose_category, pad=6, button_dict=self.category_buttons)

        for text, cmd in (('Начать игру', self.start), ('Выход', self.root.destroy)):
            self.make_button(f, text, cmd, font_key='menu_btn', bg=COLOR['primary'], fg='white', padx=14, pady=6).pack(pady=8)

        self.make_label(f, 'Легкий: 3–5 | Средний: 6–8 | Сложный: 9+\nПодсказок: 3 за игру (без штрафа)',
                        font_key='dialog_msg', bg=COLOR['bg_main'], fg='#4078c0', justify='center').pack(pady=12)
        self.stats_label = self.make_label(f, self.board.summary(), font_key='stats', bg=COLOR['bg_main'], fg=COLOR['stats'], justify='center')
        self.stats_label.pack(pady=8)

    def update_menu_buttons(self, button_dict, selected):
        """Обновляет стили кнопок без перерисовки всего меню"""
        for item, btn in button_dict.items():
            if item == selected:
                btn.config(bg=COLOR['option_active'])
            else:
                btn.config(bg=COLOR['option_inactive'])

    def show_dialog(self, title, message, kind='info'):
        style = DIALOG_STYLES.get(kind, DIALOG_STYLES['info'])
        win = tk.Toplevel(self.root)
        win.title(title)
        win.configure(bg=style['border'])
        win.resizable(False, False)
        win.transient(self.root)
        win.grab_set()

        width, height = 460, 220
        self.root.update_idletasks()
        rx = self.root.winfo_rootx(); ry = self.root.winfo_rooty()
        rw = self.root.winfo_width() or width; rh = self.root.winfo_height() or height
        x = rx + (rw - width) // 2; y = ry + (rh - height) // 2
        win.geometry(f"{width}x{height}+{max(x,50)}+{max(y,50)}")

        container = tk.Frame(win, bg=style['bg'], padx=26, pady=24)
        container.pack(expand=True, fill='both')
        tk.Label(container, text=style['icon'], font=('Segoe UI Emoji', 48), bg=style['bg']).grid(row=0, column=0, rowspan=2, padx=(0,22), sticky='n')
        self.make_label(container, title, 'dialog_title', bg=style['bg'], fg=style['fg']).grid(row=0, column=1, sticky='w')
        self.make_label(container, message, 'dialog_msg', bg=style['bg'], fg=style['fg'], wraplength=320, justify='left').grid(row=1, column=1, sticky='w')

        def close_dialog(*_):
            win.grab_release(); win.destroy()
            entry = getattr(self, 'entry', None)
            if entry: entry.focus_set()

        btn = self.make_button(container, 'Окей', close_dialog, font_key='dialog_btn', bg=style['accent'], fg='white', relief='flat', padx=18, pady=6)
        btn.grid(row=2, column=0, columnspan=2, pady=(24,0))
        win.bind('<Return>', close_dialog)
        btn.focus_set(); self.root.wait_window(win)

    def choose_level(self, name):
        self.level = name
        self.update_menu_buttons(self.level_buttons, name)

    def choose_category(self, cat):
        self.category = cat
        self.update_menu_buttons(self.category_buttons, cat)

    def start(self):
        self.clear()
        top = tk.Frame(self.root, bg=COLOR['bg_main']); top.pack(fill='x')
        header_box = tk.Frame(top, bg=COLOR['bg_main']); header_box.pack(pady=12)
        self.make_label(header_box, 'ВИСЕЛИЦА', 'header', fg=COLOR['secondary'], bg=COLOR['bg_main']).pack()
        self.make_label(header_box, f'Сложность: {self.level}', 'subtitle', fg=COLOR['secondary'], bg=COLOR['bg_main']).pack(pady=(4,0))
        self.make_label(header_box, f'Категория: {self.category}', 'subtitle', fg=COLOR['secondary'], bg=COLOR['bg_main']).pack(pady=(2,0))
        hints = tk.Frame(top, bg=COLOR['bg_main']); hints.pack(pady=(0,10))
        self.make_label(hints, 'Подсказки:', 'subtitle', fg=COLOR['hint_title'], bg=COLOR['bg_main']).pack(side='left')
        self.hints_frame = tk.Frame(hints, bg=COLOR['bg_main']); self.hints_frame.pack(side='left', padx=10)
        self.hints_counter_label = self.make_label(hints, f"{MAX_HINTS}/{MAX_HINTS}", 'hint', fg=COLOR['stats'], bg=COLOR['bg_main'])
        self.hints_counter_label.pack(side='left')

        content = tk.Frame(self.root, bg=COLOR['bg_main']); content.pack(expand=True, fill='both', padx=20, pady=10)
        content.grid_columnconfigure(0, weight=1)
        center = tk.Frame(content, bg=COLOR['bg_main']); center.grid(row=0, column=0, sticky='n')

        self.canvas = tk.Canvas(center, width=320, height=400, bg=COLOR['bg_main'], highlightthickness=0)
        self.canvas.pack(side='left', padx=(20,40), pady=20)

        right = tk.Frame(center, bg=COLOR['bg_main']); right.pack(side='left', anchor='n')
        self.lbl_word_frame = tk.Frame(right, bg=COLOR['bg_main']); self.lbl_word_frame.pack(pady=10)
        label_specs = [
            ('lbl_info', 'label', COLOR['bg_main'], COLOR['info'], 4),
            ('lbl_hint', 'hint', COLOR['bg_main'], COLOR['hint'], 2),
            ('lbl_used', 'used', COLOR['bg_main'], COLOR['used_letters'], 6)
        ]
        for attr, font_key, bg, fg, pad in label_specs:
            lbl = self.make_label(right, font_key=font_key, bg=bg, fg=fg)
            setattr(self, attr, lbl)
            lbl.pack(pady=pad)

        inp = tk.Frame(right, bg=COLOR['bg_main']); inp.pack(pady=8)
        self.entry = tk.Entry(inp, font=FONT['entry'], width=2, justify='center', fg=COLOR['secondary'], bg='#fafafa')
        self.entry.grid(row=0, column=0)
        self.entry.bind('<Return>', lambda e: self.check_letter())
        self.make_button(inp, 'Угадать', self.check_letter, font_key='label', bg=COLOR['btn_guess'], fg='black', border_color=COLOR['btn_border']).grid(row=0, column=1, padx=10)
        self.make_button(inp, 'Подсказка', self.use_hint, font_key='hint', bg=COLOR['btn_guess'], fg='black', border_color=COLOR['btn_border']).grid(row=0, column=2)

        ctrl = tk.Frame(right, bg=COLOR['bg_main']); ctrl.pack(pady=8)
        self.make_button(ctrl, 'В меню', self.menu, font_key='stats_small', bg=COLOR['option_active'], fg='black', border_color=COLOR['btn_border']).pack(side='left', padx=8)

        self.lbl_stats = self.make_label(right, font_key='stats_small', bg=COLOR['bg_main'], fg=COLOR['stats'], justify='center'); self.lbl_stats.pack(pady=10)

        self.new_game()

    def render_hint_tokens(self):
        if not self.hints_frame: return
        for w in self.hints_frame.winfo_children(): w.destroy()
        rem = self.state.remaining_hints()
        for i in range(self.state.max_hints):
            self.make_label(self.hints_frame, '●', 'token', fg=COLOR['hint_token_active'] if i < rem else COLOR['hint_token_dead'], bg=COLOR['bg_main']).pack(side='left', padx=4)

    def new_game(self):
        word = self.provider.pick(self.category, LEVELS[self.level])
        self.state.start(word)
        self.entry.delete(0, tk.END)
        self.update_labels(); self.draw_hangman()

    def update_labels(self):
        s = self.state
        used = ', '.join(sorted(s.used)) or '—'
        for w in self.lbl_word_frame.winfo_children(): w.destroy()
        for letter in s.guessed:
            box = tk.Frame(self.lbl_word_frame, bg=COLOR['bg_main'], relief='solid', borderwidth=3, width=50, height=60)
            box.pack(side='left', padx=3); box.pack_propagate(False)
            tk.Label(box, text=letter.upper() if letter != '_' else '', font=FONT['word'], bg=COLOR['bg_main'], fg=COLOR['word']).place(relx=0.5, rely=0.5, anchor='center')
        if self.lbl_info: self.lbl_info.config(text=f'Попыток осталось: {s.remaining_tries()}')
        if self.lbl_hint: self.lbl_hint.config(text=f'Подсказок осталось: {s.remaining_hints()}')
        if self.lbl_used: self.lbl_used.config(text=f'Использованные буквы: {used}')
        if self.lbl_stats: self.lbl_stats.config(text=self.board.summary())
        self.render_hint_tokens()
        if self.hints_counter_label:
            self.hints_counter_label.config(text=f"{s.remaining_hints()}/{s.max_hints}")

    def check_letter(self):
        l = self.entry.get().strip().lower(); self.entry.delete(0, tk.END)
        res = self.state.guess(l)
        if res == 'invalid': return self.show_dialog('Ошибка ввода', 'Введите одну букву (кириллица или латиница).', 'warning')
        if res == 'repeat': return self.show_dialog('Предупреждение', 'Эта буква уже использована.', 'info')
        self.update_labels(); self.draw_hangman(); self.evaluate()

    def use_hint(self):
        l = self.state.reveal_hint()
        if not l: return self.show_dialog('Подсказок нет', 'Все подсказки израсходованы или слово разгадано.', 'warning')
        self.show_dialog('Подсказка', f'Открыта буква "{l.upper()}"', 'info')
        self.update_labels(); self.draw_hangman(); self.evaluate()

    def evaluate(self):
        if self.state.is_won():
            self.show_dialog('Победа!', f'Вы угадали слово "{self.state.word.upper()}".', 'success')
            self.board.record('win', self.state.hints_used); self.new_game(); return
        if self.state.is_lost():
            self.draw_hangman(); self.show_dialog('Поражение', f'Правильное слово: "{self.state.word.upper()}".', 'error')
            self.board.record('lose', self.state.hints_used); self.new_game()

    def draw_hangman(self):
        c = self.canvas; c.delete('all'); t = self.state.tries; black = HUMAN['black']
        if t >= 1: c.create_line(40,390,280,390,width=10,fill='#adb5bd')
        if t >= 2: c.create_line(80,390,80,30,width=10,fill='#adb5bd')
        if t >= 3: c.create_line(80,30,220,30,width=10,fill='#adb5bd')
        if t >= 4: c.create_line(220,30,220,90,width=8,fill=HUMAN['rope'])
        if t >= 5:
            c.create_oval(185,90,255,160,fill=HUMAN['skin'],outline=HUMAN['outline'],width=3)
            c.create_oval(205,115,215,125,fill=black,outline='')
            c.create_oval(225,115,235,125,fill=black,outline='')
            if t <= 5: c.create_arc(205,125,235,150,start=200,extent=140,style=tk.ARC,width=3)
            elif t == 6: c.create_line(208,142,232,142,width=3)
            else: c.create_arc(205,140,235,160,start=20,extent=140,style=tk.ARC,width=3)
        if t >= 6: c.create_line(220,160,220,280,width=6,fill=black)
        if t >= 7:
            c.create_line(220,180,175,230,width=6,fill=black,capstyle='round')
            c.create_line(220,180,265,230,width=6,fill=black,capstyle='round')
        if t >= 8:
            c.create_line(220,280,195,350,width=7,fill=black,capstyle='round')
            c.create_line(220,280,245,350,width=7,fill=black,capstyle='round')
            c.create_oval(188,348,208,360,fill=black,outline='')
            c.create_oval(238,348,258,360,fill=black,outline='')

def run_game():
    try:
        root = tk.Tk()
        HangmanGame(root)
        root.mainloop()
    except Exception as e:
        print(f'Ошибка: {e}')
