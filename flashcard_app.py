"""
Flashcard App - Tkinter Desktop GUI
------------------------------------
A simple flashcard study app.

Features:
- Add / edit / delete flashcards
- Organize cards into decks
- Click a card (or press Space) to flip between question and answer
- Next / Previous navigation, with shuffle
- Mark cards as "Known" / "Still Learning" and track your score
- Cards are saved automatically to flashcards.json (in the same folder
  as this script) so your deck persists between runs

Run with:
    python flashcard_app.py

No external dependencies - uses only the Python standard library
(tkinter + json), so it should run anywhere Python 3 is installed.
"""

import json
import os
import random
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flashcards.json")

DEFAULT_DECK = "General"

SAMPLE_DATA = {
    "General Knowledge (105)": [
        {"question": "What is the capital of France?", "answer": "Paris"},
        {"question": "What is the capital of Japan?", "answer": "Tokyo"},
        {"question": "What is the capital of Italy?", "answer": "Rome"},
        {"question": "What is the capital of Germany?", "answer": "Berlin"},
        {"question": "What is the capital of Spain?", "answer": "Madrid"},
        {"question": "What is the capital of Russia?", "answer": "Moscow"},
        {"question": "What is the capital of Canada?", "answer": "Ottawa"},
        {"question": "What is the capital of Australia?", "answer": "Canberra"},
        {"question": "What is the capital of Egypt?", "answer": "Cairo"},
        {"question": "What is the capital of Brazil?", "answer": "Brasília"},
        {"question": "What is the capital of China?", "answer": "Beijing"},
        {"question": "What is the capital of India?", "answer": "New Delhi"},
        {"question": "What is the capital of South Korea?", "answer": "Seoul"},
        {"question": "What is the capital of Mexico?", "answer": "Mexico City"},
        {"question": "What is the capital of Argentina?", "answer": "Buenos Aires"},
        {"question": "What is the largest ocean on Earth?", "answer": "Pacific Ocean"},
        {"question": "What is the longest river in the world?", "answer": "The Nile River"},
        {"question": "What is the tallest mountain in the world?", "answer": "Mount Everest"},
        {"question": "What is the largest hot desert in the world?", "answer": "Sahara Desert"},
        {"question": "What is the smallest country in the world?", "answer": "Vatican City"},
        {"question": "How many continents are there?", "answer": "7"},
        {"question": "How many planets are in our solar system?", "answer": "8"},
        {"question": "What planet is known as the Red Planet?", "answer": "Mars"},
        {"question": "What is the closest planet to the Sun?", "answer": "Mercury"},
        {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"},
        {"question": "What galaxy is Earth located in?", "answer": "The Milky Way"},
        {"question": "What is the chemical symbol for gold?", "answer": "Au"},
        {"question": "What is the chemical formula for water?", "answer": "H2O"},
        {"question": "What gas do plants absorb from the atmosphere?", "answer": "Carbon dioxide"},
        {"question": "What is often called the powerhouse of the cell?", "answer": "Mitochondria"},
        {"question": "How many bones are in the adult human body?", "answer": "206"},
        {"question": "What is the largest organ in the human body?", "answer": "Skin"},
        {"question": "What is the freezing point of water in Celsius?", "answer": "0°C"},
        {"question": "What is the boiling point of water in Celsius?", "answer": "100°C"},
        {"question": "What force pulls objects toward the Earth?", "answer": "Gravity"},
        {"question": "Who developed the theory of relativity?", "answer": "Albert Einstein"},
        {"question": "Who is credited with discovering gravity via a falling apple?", "answer": "Isaac Newton"},
        {"question": "Who painted the Mona Lisa?", "answer": "Leonardo da Vinci"},
        {"question": "Who wrote Romeo and Juliet?", "answer": "William Shakespeare"},
        {"question": "Who wrote the play Hamlet?", "answer": "William Shakespeare"},
        {"question": "Who was the first President of the United States?", "answer": "George Washington"},
        {"question": "Who was the primary author of the Declaration of Independence?", "answer": "Thomas Jefferson"},
        {"question": "In which year did World War II end?", "answer": "1945"},
        {"question": "In which year did World War I begin?", "answer": "1914"},
        {"question": "Which ancient civilization built the pyramids of Giza?", "answer": "The Ancient Egyptians"},
        {"question": "In which country is the Great Wall located?", "answer": "China"},
        {"question": "Which empire was ruled by Julius Caesar?", "answer": "The Roman Empire"},
        {"question": "In what year did the Titanic sink?", "answer": "1912"},
        {"question": "What is the currency of Japan?", "answer": "Yen"},
        {"question": "What is the currency of the United Kingdom?", "answer": "Pound Sterling"},
        {"question": "What is the currency of the United States?", "answer": "US Dollar"},
        {"question": "What currency is used in most of the European Union?", "answer": "Euro"},
        {"question": "What language has the most native speakers worldwide?", "answer": "Mandarin Chinese"},
        {"question": "What is the official language of Brazil?", "answer": "Portuguese"},
        {"question": "What is the national sport of Japan?", "answer": "Sumo wrestling"},
        {"question": "How many players are on a soccer team on the field?", "answer": "11"},
        {"question": "How many players are on a basketball team on the court at once?", "answer": "5"},
        {"question": "In which sport would you perform a slam dunk?", "answer": "Basketball"},
        {"question": "How many rings are on the Olympic flag?", "answer": "5"},
        {"question": "In which year were the first modern Olympic Games held?", "answer": "1896"},
        {"question": "Which country hosted the 2016 Summer Olympics?", "answer": "Brazil"},
        {"question": "Which sport is often called 'the beautiful game'?", "answer": "Football (soccer)"},
        {"question": "What musical instrument typically has 88 keys?", "answer": "Piano"},
        {"question": "Who composed the Ninth Symphony?", "answer": "Ludwig van Beethoven"},
        {"question": "What does DNA stand for?", "answer": "Deoxyribonucleic acid"},
        {"question": "What is the study of living organisms called?", "answer": "Biology"},
        {"question": "What is the study of celestial objects called?", "answer": "Astronomy"},
        {"question": "What is the study of earthquakes called?", "answer": "Seismology"},
        {"question": "What is the hardest natural substance on Earth?", "answer": "Diamond"},
        {"question": "What metal is liquid at room temperature?", "answer": "Mercury"},
        {"question": "What is the most abundant gas in Earth's atmosphere?", "answer": "Nitrogen"},
        {"question": "How many colors are traditionally listed in a rainbow?", "answer": "7"},
        {"question": "What is the approximate speed of light in km/s?", "answer": "About 300,000 km/s"},
        {"question": "How many degrees are in a right angle?", "answer": "90 degrees"},
        {"question": "How many sides does a hexagon have?", "answer": "6"},
        {"question": "What is the value of Pi to two decimal places?", "answer": "3.14"},
        {"question": "What is 7 multiplied by 8?", "answer": "56"},
        {"question": "What is 15% of 200?", "answer": "30"},
        {"question": "What is the square root of 144?", "answer": "12"},
        {"question": "What is 9 squared?", "answer": "81"},
        {"question": "How many minutes are in a full day?", "answer": "1440"},
        {"question": "How many seconds are in an hour?", "answer": "3600"},
        {"question": "What is the next prime number after 7?", "answer": "11"},
        {"question": "What is the sum of the interior angles of a triangle?", "answer": "180 degrees"},
        {"question": "Which company created the iPhone?", "answer": "Apple"},
        {"question": "Who co-founded Microsoft along with Paul Allen?", "answer": "Bill Gates"},
        {"question": "What does 'www' stand for?", "answer": "World Wide Web"},
        {"question": "What programming language is named after a snake?", "answer": "Python"},
        {"question": "What does CPU stand for?", "answer": "Central Processing Unit"},
        {"question": "What does HTML stand for?", "answer": "HyperText Markup Language"},
        {"question": "Who is often called the father of computers?", "answer": "Charles Babbage"},
        {"question": "Which fruit is famous for the saying 'keeps the doctor away'?", "answer": "Apple"},
        {"question": "What vegetable is Popeye famous for eating?", "answer": "Spinach"},
        {"question": "What is the main ingredient in guacamole?", "answer": "Avocado"},
        {"question": "What drink is made from fermented grapes?", "answer": "Wine"},
        {"question": "What is the most widely consumed beverage after water?", "answer": "Tea"},
        {"question": "What is the tallest animal in the world?", "answer": "Giraffe"},
        {"question": "What is the fastest land animal?", "answer": "Cheetah"},
        {"question": "What is the largest mammal in the world?", "answer": "Blue whale"},
        {"question": "How many legs does a spider have?", "answer": "8"},
        {"question": "What do bees produce?", "answer": "Honey"},
        {"question": "What is a group of lions called?", "answer": "A pride"},
        {"question": "What is a group of wolves called?", "answer": "A pack"},
        {"question": "What is the loudest animal on Earth?", "answer": "The blue whale"},
        {"question": "Which bird is known for its inability to fly but is a fast runner?", "answer": "Ostrich"},
        {"question": "What is the only mammal capable of true flight?", "answer": "Bat"},
        {"question": "What do you call an animal that eats both plants and meat?", "answer": "Omnivore"},
        {"question": "What is the largest bird in the world?", "answer": "Ostrich"},
        {"question": "How many hearts does an octopus have?", "answer": "3"},
        {"question": "What is the process by which plants make food using sunlight?", "answer": "Photosynthesis"},
    ]
}


class FlashcardApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flashcards")
        self.geometry("560x480")
        self.minsize(480, 420)
        self.configure(bg="#1e1e2e")

        self.decks = self.load_data()
        self.current_deck = list(self.decks.keys())[0]
        self.order = []
        self.index = 0
        self.showing_answer = False
        self.known_count = 0
        self.learning_count = 0

        self.quiz_active = False
        self.quiz_seconds_total = 60
        self.quiz_seconds_left = 60
        self.quiz_timer_job = None

        self._build_ui()
        self._reset_session()

    # ---------------------------------------------------------- data
    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if data:
                    return data
            except (json.JSONDecodeError, OSError):
                pass
        return json.loads(json.dumps(SAMPLE_DATA))  # deep copy

    def save_data(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.decks, f, indent=2, ensure_ascii=False)
        except OSError as e:
            messagebox.showerror("Save error", f"Could not save flashcards:\n{e}")

    # ---------------------------------------------------------- UI
    def _build_ui(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        # --- top bar: deck selector + deck management ---
        top = tk.Frame(self, bg="#1e1e2e")
        top.pack(fill="x", padx=16, pady=(14, 6))

        tk.Label(top, text="Deck:", bg="#1e1e2e", fg="#cdd6f4",
                 font=("Segoe UI", 11)).pack(side="left")

        self.deck_var = tk.StringVar(value=self.current_deck)
        self.deck_menu = ttk.Combobox(top, textvariable=self.deck_var,
                                       values=list(self.decks.keys()),
                                       state="readonly", width=20)
        self.deck_menu.pack(side="left", padx=8)
        self.deck_menu.bind("<<ComboboxSelected>>", self._on_deck_change)

        self.new_deck_btn = tk.Button(top, text="+ New Deck", command=self._new_deck,
                                       bg="#313244", fg="#cdd6f4", relief="flat",
                                       activebackground="#45475a")
        self.new_deck_btn.pack(side="left", padx=4)
        self.delete_deck_btn = tk.Button(top, text="Delete Deck", command=self._delete_deck,
                                          bg="#313244", fg="#cdd6f4", relief="flat",
                                          activebackground="#45475a")
        self.delete_deck_btn.pack(side="left", padx=4)

        self.timer_label = tk.Label(top, text="", bg="#1e1e2e", fg="#f9e2af",
                                     font=("Segoe UI", 12, "bold"))
        self.timer_label.pack(side="right", padx=(0, 14))

        self.progress_label = tk.Label(top, text="", bg="#1e1e2e", fg="#a6adc8",
                                        font=("Segoe UI", 10))
        self.progress_label.pack(side="right")

        # --- card area ---
        card_frame = tk.Frame(self, bg="#1e1e2e")
        card_frame.pack(fill="both", expand=True, padx=16, pady=10)

        self.card_canvas = tk.Frame(card_frame, bg="#313244", bd=0,
                                     highlightthickness=1,
                                     highlightbackground="#45475a")
        self.card_canvas.pack(fill="both", expand=True)
        self.card_canvas.bind("<Button-1>", lambda e: self.flip_card())

        self.side_label = tk.Label(self.card_canvas, text="QUESTION",
                                    bg="#313244", fg="#89b4fa",
                                    font=("Segoe UI", 10, "bold"))
        self.side_label.pack(pady=(24, 4))

        self.card_text = tk.Label(self.card_canvas, text="", bg="#313244",
                                   fg="#cdd6f4", font=("Segoe UI", 18),
                                   wraplength=460, justify="center")
        self.card_text.pack(expand=True, padx=20, pady=10)
        self.card_text.bind("<Button-1>", lambda e: self.flip_card())

        hint = tk.Label(self.card_canvas, text="(click card or press Space to flip)",
                         bg="#313244", fg="#7f849c", font=("Segoe UI", 9))
        hint.pack(pady=(0, 14))

        # --- navigation ---
        nav = tk.Frame(self, bg="#1e1e2e")
        nav.pack(fill="x", padx=16, pady=6)

        self.prev_btn = tk.Button(nav, text="⟵ Prev", width=10, command=self.prev_card,
                                   bg="#313244", fg="#cdd6f4", relief="flat")
        self.prev_btn.pack(side="left")
        self.shuffle_btn = tk.Button(nav, text="Shuffle", width=10, command=self.shuffle_deck,
                                      bg="#313244", fg="#cdd6f4", relief="flat")
        self.shuffle_btn.pack(side="left", padx=6)
        self.next_btn = tk.Button(nav, text="Next ⟶", width=10, command=self.next_card,
                                   bg="#313244", fg="#cdd6f4", relief="flat")
        self.next_btn.pack(side="left")

        self.wrong_btn = tk.Button(nav, text="✗ Still Learning", command=lambda: self.grade(False),
                                    bg="#f38ba8", fg="#1e1e2e", relief="flat")
        self.wrong_btn.pack(side="right", padx=4)
        self.right_btn = tk.Button(nav, text="✓ Known", command=lambda: self.grade(True),
                                    bg="#a6e3a1", fg="#1e1e2e", relief="flat")
        self.right_btn.pack(side="right", padx=4)

        # --- quiz mode (1-minute timed quiz) ---
        quiz_row = tk.Frame(self, bg="#1e1e2e")
        quiz_row.pack(fill="x", padx=16, pady=(0, 6))

        self.quiz_btn = tk.Button(quiz_row, text="⏱ Start 1-Minute Quiz", command=self.start_quiz,
                                   bg="#f9e2af", fg="#1e1e2e", relief="flat",
                                   font=("Segoe UI", 10, "bold"))
        self.quiz_btn.pack(fill="x")

        # --- manage cards ---
        manage = tk.Frame(self, bg="#1e1e2e")
        manage.pack(fill="x", padx=16, pady=(6, 14))

        self.add_btn = tk.Button(manage, text="+ Add Card", command=self._add_card,
                                  bg="#89b4fa", fg="#1e1e2e", relief="flat")
        self.add_btn.pack(side="left")
        self.edit_btn = tk.Button(manage, text="Edit Card", command=self._edit_card,
                                   bg="#313244", fg="#cdd6f4", relief="flat")
        self.edit_btn.pack(side="left", padx=6)
        self.delete_btn = tk.Button(manage, text="Delete Card", command=self._delete_card,
                                     bg="#313244", fg="#cdd6f4", relief="flat")
        self.delete_btn.pack(side="left")

        self.bind("<space>", lambda e: self.flip_card())
        self.bind("<Right>", lambda e: self.next_card())
        self.bind("<Left>", lambda e: self.prev_card())
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    # ---------------------------------------------------------- session
    def _reset_session(self):
        cards = self.decks.get(self.current_deck, [])
        self.order = list(range(len(cards)))
        self.index = 0
        self.showing_answer = False
        self.known_count = 0
        self.learning_count = 0
        self._render_card()

    def _on_deck_change(self, event=None):
        self.current_deck = self.deck_var.get()
        self._reset_session()

    def current_cards(self):
        return self.decks.get(self.current_deck, [])

    def _render_card(self):
        cards = self.current_cards()
        if not cards:
            self.side_label.config(text="")
            self.card_text.config(text="This deck is empty.\nClick '+ Add Card' to create one.")
            self.progress_label.config(text="")
            return

        real_idx = self.order[self.index]
        card = cards[real_idx]
        self.showing_answer = False
        self.side_label.config(text="QUESTION")
        self.card_text.config(text=card["question"])
        self.progress_label.config(
            text=f"Card {self.index + 1} / {len(cards)}   |   "
                 f"✓ {self.known_count}   ✗ {self.learning_count}"
        )

    def flip_card(self):
        cards = self.current_cards()
        if not cards:
            return
        real_idx = self.order[self.index]
        card = cards[real_idx]
        self.showing_answer = not self.showing_answer
        if self.showing_answer:
            self.side_label.config(text="ANSWER")
            self.card_text.config(text=card["answer"])
        else:
            self.side_label.config(text="QUESTION")
            self.card_text.config(text=card["question"])

    def next_card(self):
        cards = self.current_cards()
        if not cards:
            return
        self.index = (self.index + 1) % len(cards)
        self._render_card()

    def prev_card(self):
        cards = self.current_cards()
        if not cards:
            return
        self.index = (self.index - 1) % len(cards)
        self._render_card()

    def shuffle_deck(self):
        random.shuffle(self.order)
        self.index = 0
        self._render_card()

    def grade(self, known):
        cards = self.current_cards()
        if not cards:
            return
        if known:
            self.known_count += 1
        else:
            self.learning_count += 1
        self._render_card()  # refresh score display before advancing
        self.next_card()

    # ---------------------------------------------------------- timed quiz
    def start_quiz(self):
        if self.quiz_active:
            return
        cards = self.current_cards()
        if not cards:
            messagebox.showinfo("No cards", "Add some cards to this deck first.")
            return

        self.quiz_active = True
        self.order = list(range(len(cards)))
        random.shuffle(self.order)
        self.index = 0
        self.known_count = 0
        self.learning_count = 0
        self.quiz_seconds_left = self.quiz_seconds_total
        self._render_card()

        # Lock controls that shouldn't be touched mid-quiz
        self.quiz_btn.config(state="disabled", text="⏱ Quiz in progress…")
        self.deck_menu.config(state="disabled")
        for b in (self.add_btn, self.edit_btn, self.delete_btn,
                  self.new_deck_btn, self.delete_deck_btn):
            b.config(state="disabled")

        self._quiz_tick()

    def _quiz_tick(self):
        if not self.quiz_active:
            return
        self.timer_label.config(text=f"⏱ {self.quiz_seconds_left}s")
        if self.quiz_seconds_left <= 0:
            self._end_quiz()
            return
        self.quiz_seconds_left -= 1
        self.quiz_timer_job = self.after(1000, self._quiz_tick)

    def _end_quiz(self):
        self.quiz_active = False
        if self.quiz_timer_job is not None:
            try:
                self.after_cancel(self.quiz_timer_job)
            except tk.TclError:
                pass
            self.quiz_timer_job = None

        self.timer_label.config(text="")
        self.quiz_btn.config(state="normal", text="⏱ Start 1-Minute Quiz")
        self.deck_menu.config(state="readonly")
        for b in (self.add_btn, self.edit_btn, self.delete_btn,
                  self.new_deck_btn, self.delete_deck_btn):
            b.config(state="normal")

        total = self.known_count + self.learning_count
        pct = f" ({round(100 * self.known_count / total)}%)" if total else ""
        messagebox.showinfo(
            "Time's Up!",
            f"⏱ Your 1-minute quiz is over!\n\n"
            f"✓ Correct: {self.known_count}{pct}\n"
            f"✗ Still Learning: {self.learning_count}\n"
            f"Total answered: {total}"
        )

    # ---------------------------------------------------------- deck management
    def _new_deck(self):
        name = simpledialog.askstring("New Deck", "Enter a name for the new deck:", parent=self)
        if not name:
            return
        name = name.strip()
        if not name:
            return
        if name in self.decks:
            messagebox.showinfo("Deck exists", "A deck with that name already exists.")
            return
        self.decks[name] = []
        self.deck_menu.config(values=list(self.decks.keys()))
        self.deck_var.set(name)
        self.current_deck = name
        self._reset_session()
        self.save_data()

    def _delete_deck(self):
        if len(self.decks) <= 1:
            messagebox.showinfo("Can't delete", "You need at least one deck.")
            return
        if not messagebox.askyesno("Delete Deck", f"Delete deck '{self.current_deck}' and all its cards?"):
            return
        del self.decks[self.current_deck]
        self.current_deck = list(self.decks.keys())[0]
        self.deck_menu.config(values=list(self.decks.keys()))
        self.deck_var.set(self.current_deck)
        self._reset_session()
        self.save_data()

    # ---------------------------------------------------------- card management
    def _add_card(self):
        q = simpledialog.askstring("Add Card", "Question:", parent=self)
        if q is None or not q.strip():
            return
        a = simpledialog.askstring("Add Card", "Answer:", parent=self)
        if a is None or not a.strip():
            return
        self.decks.setdefault(self.current_deck, []).append(
            {"question": q.strip(), "answer": a.strip()}
        )
        self._reset_session()
        self.save_data()

    def _edit_card(self):
        cards = self.current_cards()
        if not cards:
            messagebox.showinfo("No card", "There is no card to edit.")
            return
        real_idx = self.order[self.index]
        card = cards[real_idx]

        q = simpledialog.askstring("Edit Card", "Question:", initialvalue=card["question"], parent=self)
        if q is None or not q.strip():
            return
        a = simpledialog.askstring("Edit Card", "Answer:", initialvalue=card["answer"], parent=self)
        if a is None or not a.strip():
            return
        card["question"] = q.strip()
        card["answer"] = a.strip()
        self._render_card()
        self.save_data()

    def _delete_card(self):
        cards = self.current_cards()
        if not cards:
            return
        if not messagebox.askyesno("Delete Card", "Delete this card?"):
            return
        real_idx = self.order[self.index]
        del cards[real_idx]
        self._reset_session()
        self.save_data()

    # ---------------------------------------------------------- close
    def _on_close(self):
        if self.quiz_timer_job is not None:
            try:
                self.after_cancel(self.quiz_timer_job)
            except tk.TclError:
                pass
        self.save_data()
        self.destroy()


if __name__ == "__main__":
    app = FlashcardApp()
    app.mainloop()
