import tkinter as tk
from tkinter import messagebox
import random
import csv

# Load categories from CSV
def load_categories(filename):
    categories = []
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            categories.extend(row)
    return categories

categories = load_categories('categories.csv')

# Deck: 2 of each number 1-10
deck = [i for i in range(1, 11)] * 2
random.shuffle(deck)

CARD_HEIGHT = 50
CARD_PADDING = 5

class CardGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Vertailupeli")
        self.root.geometry("900x700")

        self.cards = []  # List of dicts: {'category': str, 'answer': str, 'number': int}
        self.current_card = None
        self.current_number = None
        self.selected_categories = []
        self.answer_input = tk.StringVar()
        self.dragging = False
        self.drag_card_index = None
        self.drag_current_y = None

        # Left side: list of cards with scrollbar
        self.canvas_frame = tk.Frame(root)
        self.canvas_frame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.Y)
        
        self.canvas = tk.Canvas(self.canvas_frame, width=350, height=600, bg='white', relief=tk.SUNKEN, borderwidth=2)
        self.scrollbar = tk.Scrollbar(self.canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.canvas.bind('<Button-1>', self.start_drag)
        self.canvas.bind('<B1-Motion>', self.drag)
        self.canvas.bind('<ButtonRelease-1>', self.stop_drag)

        # Right side: controls
        self.control_frame = tk.Frame(root)
        self.control_frame.pack(side=tk.RIGHT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        # Header label
        self.header_label = tk.Label(self.control_frame, text="", font=("Arial", 14, "bold"))
        self.header_label.pack(pady=10)

        # Anna numero button
        self.anna_numero_button = tk.Button(self.control_frame, text="Anna numero", command=self.draw_card, 
                                            font=("Arial", 12), bg="lightblue")
        self.anna_numero_button.pack(pady=10)

        # Number display
        self.number_label = tk.Label(self.control_frame, text="", font=("Arial", 16, "bold"), fg="red")
        self.number_label.pack(pady=10)

        # Categories
        self.categories_label = tk.Label(self.control_frame, text="Valitse kategoria:", font=("Arial", 10))
        self.categories_label.pack(pady=5)

        self.category_var = tk.IntVar()
        self.category_radios = []
        for i in range(3):
            rb = tk.Radiobutton(self.control_frame, text="", variable=self.category_var, value=i, 
                               font=("Arial", 11))
            rb.pack(anchor=tk.W, padx=20)
            self.category_radios.append(rb)

        self.name_input = tk.StringVar()
        self.name_label = tk.Label(self.control_frame, text="Nimi (valinnainen):", font=("Arial", 10))
        self.name_entry = tk.Entry(self.control_frame, textvariable=self.name_input, font=("Arial", 11))

        # Answer label and entry (initially hidden)
        self.answer_label = tk.Label(self.control_frame, text="Vastaus:", font=("Arial", 10))
        self.answer_entry = tk.Entry(self.control_frame, textvariable=self.answer_input, font=("Arial", 11))
        self.answer_entry.bind('<Return>', self.submit_answer)

        # Submit button (initially hidden)
        self.submit_button = tk.Button(self.control_frame, text="Vastaa", command=self.submit_answer,
                                       font=("Arial", 12), bg="lightgreen")

        # Paljasta button
        self.paljasta_button = tk.Button(self.control_frame, text="Paljasta kaikki", command=self.reveal_numbers,
                                         font=("Arial", 12), bg="lightyellow")
        self.paljasta_button.pack(pady=10)

        # Initialize categories
        self.refresh_categories()

    def refresh_categories(self):
        self.selected_categories = random.sample(categories, 3)
        for i, cat in enumerate(self.selected_categories):
            self.category_radios[i].config(text=cat)
        self.category_var.set(0)

    def draw_card(self):
        if not deck:
            messagebox.showinfo("Peli päättyi", "Kortteja ei enää jäljellä!")
            return
        
        self.current_number = deck.pop()
        self.number_label.config(text=f"Sait numeron {self.current_number}")
        self.anna_numero_button.pack_forget()  # Hide the button
        self.name_label.pack(pady=(20, 5))
        self.name_entry.pack(pady=5)
        self.answer_label.pack(pady=(15, 5))
        self.answer_entry.pack(pady=5)
        self.submit_button.pack(pady=10)  # Show submit button
        self.answer_input.set("")
        self.name_input.set("")
        self.answer_entry.focus()

    def submit_answer(self, event=None):
        if self.current_number is None:
            messagebox.showwarning("Virhe", "Anna ensin numero!")
            return
        
        answer = self.answer_input.get().strip()
        name = self.name_input.get().strip()
        if not answer:
            messagebox.showwarning("Virhe", "Kirjoita vastaus!")
            return
        
        idx = self.category_var.get()
        for existing_card in self.cards:
            existing_card['newest'] = False
        card = {
            'category': self.selected_categories[idx],
            'answer': answer,
            'name': name,
            'number': self.current_number,
            'newest': True
        }
        self.cards.append(card)
        
        # Reset for next turn
        self.current_number = None
        self.number_label.config(text="")
        self.submit_button.pack_forget()  # Hide submit button
        self.name_label.pack_forget()
        self.name_entry.pack_forget()
        self.answer_label.pack_forget()
        self.answer_entry.pack_forget()
        self.anna_numero_button.pack(pady=10)  # Show anna numero button
        self.answer_input.set("")
        self.name_input.set("")
        self.refresh_categories()
        
        # Redraw canvas
        self.redraw_cards()

    def redraw_cards(self):
        self.canvas.delete("all")
        for i, card in enumerate(self.cards):
            y = CARD_PADDING + i * (CARD_HEIGHT + CARD_PADDING)
            newest = card.get('newest', False)
            self.draw_card_rect(card, i, y, highlight=(i == self.drag_card_index and self.dragging), newest=newest)
        
        # Update scroll region
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

    def draw_card_rect(self, card, index, y, highlight=False, newest=False):
        x = 10
        w = 330
        h = CARD_HEIGHT
        
        # Draw rectangle with highlight if dragging or newest card color
        if highlight:
            fill_color = "lightcyan"
            outline_color = "red"
            outline_width = 3
        elif newest:
            fill_color = "lightgreen"
            outline_color = "darkgreen"
            outline_width = 2
        else:
            fill_color = "lightyellow"
            outline_color = "black"
            outline_width = 2
        self.canvas.create_rectangle(x, y, x + w, y + h, fill=fill_color, outline=outline_color, width=outline_width)
        
        # Draw text
        self.canvas.create_text(x + 10, y + 5, text=card['category'], anchor="nw", font=("Arial", 10, "bold"))
        if card.get('name'):
            self.canvas.create_text(x + w - 10, y + 5, text=card['name'], anchor="ne", font=("Arial", 10))
        self.canvas.create_text(x + 10, y + 20, text=card['answer'], anchor="nw", font=("Arial", 10, "bold"), width=w - 20)
        if card.get('revealed'):
            self.canvas.create_text(x + w // 2, y + h // 2, text=str(card['number']), anchor="center", font=("Arial", 24, "bold"))

    def start_drag(self, event, index=None):
        # Find which card is under the mouse
        y = self.canvas.canvasy(event.y)
        card_index = None
        for i in range(len(self.cards)):
            card_y = CARD_PADDING + i * (CARD_HEIGHT + CARD_PADDING)
            if card_y <= y <= card_y + CARD_HEIGHT:
                card_index = i
                break
        
        if card_index is not None and self.cards[card_index].get('newest', False):
            self.drag_card_index = card_index
            self.drag_current_y = y
            self.dragging = True

    def drag(self, event):
        if not self.dragging or self.drag_card_index is None or self.drag_card_index >= len(self.cards):
            self.dragging = False
            self.drag_card_index = None
            return
        
        self.drag_current_y = self.canvas.canvasy(event.y)
        self.redraw_cards_while_dragging(self.drag_current_y)

    def redraw_cards_while_dragging(self, mouse_y):
        if self.drag_card_index is None or self.drag_card_index >= len(self.cards):
            return
        
        self.canvas.delete("all")
        
        # Calculate target index based on mouse position
        target_index = int(max(0, min(len(self.cards) - 1, (mouse_y - CARD_PADDING) // (CARD_HEIGHT + CARD_PADDING))))
        
        # Create a temporary list with the dragged card removed
        temp_cards = self.cards[:self.drag_card_index] + self.cards[self.drag_card_index + 1:]
        
        # Insert the dragged card at the target position
        display_cards = temp_cards[:target_index] + [self.cards[self.drag_card_index]] + temp_cards[target_index:]
        
        # Draw all cards
        for i, card in enumerate(display_cards):
            y = CARD_PADDING + i * (CARD_HEIGHT + CARD_PADDING)
            is_dragged = (card is self.cards[self.drag_card_index])
            self.draw_card_rect(card, i, y, highlight=is_dragged)
        
        # Update scroll region
        self.canvas.config(scrollregion=self.canvas.bbox("all"))

    def stop_drag(self, event):
        if not self.dragging or self.drag_card_index is None or self.drag_card_index >= len(self.cards):
            self.dragging = False
            self.drag_card_index = None
            self.redraw_cards()
            return
        
        # Calculate final target index
        mouse_y = self.canvas.canvasy(event.y)
        target_index = int(max(0, min(len(self.cards) - 1, (mouse_y - CARD_PADDING) // (CARD_HEIGHT + CARD_PADDING))))
        
        # Only reorder if position changed
        if target_index != self.drag_card_index:
            card = self.cards.pop(self.drag_card_index)
            self.cards.insert(target_index, card)
        
        self.dragging = False
        self.drag_card_index = None
        self.redraw_cards()

    def reveal_numbers(self):
        if not self.cards:
            messagebox.showinfo("Tieto", "Ei kortteja näytettävänä!")
            return
        
        result = messagebox.askyesno("Vahvistus", "Haluatko varmasti lopettaa pelin ja paljastaa kaikki salaisuudet?")
        if result:
            for card in self.cards:
                card['revealed'] = True
            self.redraw_cards()

if __name__ == "__main__":
    root = tk.Tk()
    game = CardGame(root)
    root.mainloop()