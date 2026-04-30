import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import json
import os

class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📖 Random Quote Generator")
        self.root.geometry("650x550")
        self.root.minsize(600, 500)

        # Данные
        self.quotes = self._load_default_quotes()
        self.history_file = "quote_history.json"
        self.history = []
        
        # ⚠️ ВАЖНО: Сначала создаём UI, потом загружаем историю
        self._setup_ui()
        self._load_history()

    # ================= ДАННЫЕ =================
    def _load_default_quotes(self):
        return [
            {"text": "Жизнь — это то, что случается с тобой, пока ты строишь другие планы.", "author": "Джон Леннон", "theme": "Жизнь"},
            {"text": "Единственный способ сделать великую работу — любить то, что ты делаешь.", "author": "Стив Джобс", "theme": "Работа"},
            {"text": "Будь собой; прочие роли уже заняты.", "author": "Оскар Уайльд", "theme": "Философия"},
            {"text": "Успех — это способность идти от поражения к поражению, не теряя энтузиазма.", "author": "Уинстон Черчилль", "theme": "Успех"},
            {"text": "Свобода — это то, что вы делаете с тем, что с вами сделали.", "author": "Жан-Поль Сартр", "theme": "Философия"},
            {"text": "Не бойся идти медленно, бойся стоять на месте.", "author": "Китайская пословица", "theme": "Мудрость"},
        ]

    def _load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Гарантируем, что загруженные данные — это список
                    self.history = data if isinstance(data, list) else []
            except (json.JSONDecodeError, TypeError, ValueError):
                self.history = []
        self._refresh_history_display()

    def _save_history(self):
        with open(self.history_file, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    # ================= ЛОГИКА =================
    def generate_quote(self):
        if not self.quotes:
            messagebox.showwarning("Внимание", "Список цитат пуст.")
            return
        quote = random.choice(self.quotes)
        self._display_current(quote)
        self.history.insert(0, quote)  # новые сверху
        self._save_history()
        self._refresh_history_display()

    def add_new_quote(self):
        text = self.var_text.get().strip()
        author = self.var_author.get().strip()
        theme = self.var_theme.get().strip()

        if not text or not author or not theme:
            messagebox.showerror("Ошибка ввода", "Все поля должны быть заполнены!\nПустые строки недопустимы.")
            return

        self.quotes.append({"text": text, "author": author, "theme": theme})
        messagebox.showinfo("Успех", "Цитата добавлена в общий список.")
        self.var_text.set("")
        self.var_author.set("")
        self.var_theme.set("")

    def apply_filter(self):
        author_filter = self.var_filter_author.get().strip().lower()
        theme_filter = self.var_filter_theme.get().strip().lower()

        filtered = []
        for q in self.history:
            match_author = not author_filter or author_filter in q.get("author", "").lower()
            match_theme = not theme_filter or theme_filter in q.get("theme", "").lower()
            if match_author and match_theme:
                filtered.append(q)

        self._refresh_history_display(filtered)

    def clear_filter(self):
        self.var_filter_author.set("")
        self.var_filter_theme.set("")
        self._refresh_history_display()

    # ================= UI =================
    def _setup_ui(self):
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill=tk.BOTH, expand=True)

        # Текущая цитата
        self.lbl_current = ttk.Label(main, text="Нажмите «Сгенерировать»", wraplength=500, justify=tk.CENTER, font=("Arial", 11, "italic"))
        self.lbl_current.pack(pady=10)

        # Кнопка генерации
        ttk.Button(main, text="🎲 Сгенерировать цитату", command=self.generate_quote).pack(pady=5)

        # Фильтры
        filter_frame = ttk.LabelFrame(main, text="Фильтр истории", padding=5)
        filter_frame.pack(pady=5, fill=tk.X)

        self.var_filter_author = tk.StringVar()
        self.var_filter_theme = tk.StringVar()

        ttk.Label(filter_frame, text="Автор:").pack(side=tk.LEFT)
        ttk.Entry(filter_frame, textvariable=self.var_filter_author, width=12).pack(side=tk.LEFT, padx=2)
        ttk.Label(filter_frame, text="Тема:").pack(side=tk.LEFT)
        ttk.Entry(filter_frame, textvariable=self.var_filter_theme, width=12).pack(side=tk.LEFT, padx=2)

        ttk.Button(filter_frame, text="Применить", command=self.apply_filter).pack(side=tk.LEFT, padx=5)
        ttk.Button(filter_frame, text="Сброс", command=self.clear_filter).pack(side=tk.LEFT)

        # Добавление цитаты
        add_frame = ttk.LabelFrame(main, text="Добавить новую цитату", padding=5)
        add_frame.pack(pady=5, fill=tk.X)

        self.var_text = tk.StringVar()
        self.var_author = tk.StringVar()
        self.var_theme = tk.StringVar()

        ttk.Label(add_frame, text="Текст:").pack(side=tk.LEFT)
        ttk.Entry(add_frame, textvariable=self.var_text, width=25).pack(side=tk.LEFT, padx=2)
        ttk.Label(add_frame, text="Автор:").pack(side=tk.LEFT)
        ttk.Entry(add_frame, textvariable=self.var_author, width=12).pack(side=tk.LEFT, padx=2)
        ttk.Label(add_frame, text="Тема:").pack(side=tk.LEFT)
        ttk.Entry(add_frame, textvariable=self.var_theme, width=10).pack(side=tk.LEFT, padx=2)
        ttk.Button(add_frame, text="➕ Добавить", command=self.add_new_quote).pack(side=tk.LEFT, padx=5)

        # История
        hist_frame = ttk.LabelFrame(main, text="📜 История", padding=5)
        hist_frame.pack(pady=5, fill=tk.BOTH, expand=True)

        self.txt_history = scrolledtext.ScrolledText(hist_frame, height=10, state=tk.DISABLED, wrap=tk.WORD, font=("Consolas", 10))
        self.txt_history.pack(fill=tk.BOTH, expand=True)

    def _display_current(self, quote):
        self.lbl_current.config(text=f"«{quote['text']}»\n— {quote['author']} | [{quote['theme']}]")

    def _refresh_history_display(self, quotes=None):
        if quotes is None:
            quotes = self.history
        self.txt_history.config(state=tk.NORMAL)
        self.txt_history.delete("1.0", tk.END)
        if not quotes:
            self.txt_history.insert(tk.END, "История пуста или нет совпадений.")
        else:
            for i, q in enumerate(quotes, 1):
                self.txt_history.insert(tk.END, f"{i}. «{q['text']}» — {q['author']} [{q['theme']}]\n")
        self.txt_history.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    root.mainloop()
