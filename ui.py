import tkinter as tk
from tkinter import ttk, scrolledtext
from cyk_parser import CYKParser

class AutomataApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Automata Theory: CYK Parser (Nominal & Verbal Sentence)")
        self.root.geometry("1200x800")
        
        self.parser = CYKParser()
        self.setup_ui()
        
    def setup_ui(self):
        # --- Top Frame: Input ---
        input_frame = tk.Frame(self.root, pady=15, padx=20, bg="#2c3e50")
        input_frame.pack(fill=tk.X)
        
        tk.Label(input_frame, text="Simple Present Tense Checker", fg="white", bg="#2c3e50", font=("Arial", 16, "bold")).pack()

        entry_row = tk.Frame(input_frame, bg="#2c3e50")
        entry_row.pack(pady=10)
        
        self.entry = tk.Entry(entry_row, width=50, font=("Courier New", 14))
        self.entry.pack(side=tk.LEFT, padx=10)
        self.entry.insert(0, "he is a teacher") 
        
        btn_check = tk.Button(entry_row, text="CHECK", command=self.run_parse, 
                              bg="#27ae60", fg="white", font=("Arial", 10, "bold"), width=12)
        btn_check.pack(side=tk.LEFT, padx=5)

        btn_gen = tk.Button(entry_row, text="GENERATE", command=self.generate_sentence, 
                            bg="#2980b9", fg="white", font=("Arial", 10, "bold"), width=12)
        btn_gen.pack(side=tk.LEFT, padx=5)

        # --- Middle Area: Split View ---
        paned_window = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        paned_window.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left: Table Visualization
        self.canvas_frame = tk.LabelFrame(paned_window, text="CYK Pyramid Table", font=("Arial", 10, "bold"))
        paned_window.add(self.canvas_frame, weight=3)
        
        self.canvas = tk.Canvas(self.canvas_frame, bg="#ecf0f1", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Right: Logs
        right_frame = tk.Frame(paned_window)
        paned_window.add(right_frame, weight=1)
        
        self.result_label = tk.Label(right_frame, text="STATUS: READY", font=("Arial", 12, "bold"), 
                                     bg="#95a5a6", fg="white", pady=10)
        self.result_label.pack(fill=tk.X, pady=(0, 5))
        
        self.log_text = scrolledtext.ScrolledText(right_frame, font=("Consolas", 9), bg="#f8f9fa")
        self.log_text.pack(fill=tk.BOTH, expand=True)

    def generate_sentence(self):
        sentence = self.parser.generate_random_sentence()
        self.entry.delete(0, tk.END)
        self.entry.insert(0, sentence)
        self.run_parse()

    def run_parse(self):
        sentence = self.entry.get()
        if not sentence.strip(): return
        
        result = self.parser.parse(sentence)
        self.display_results(result)
        # Delay sedikit agar canvas sudah ter-render ukurannya
        self.root.after(100, lambda: self.draw_cyk_table(result))

    def display_results(self, result):
        if result['valid']:
            self.result_label.config(text="✓ VALID SENTENCE", bg="#2ecc71")
        else:
            self.result_label.config(text="✗ INVALID SYNTAX", bg="#e74c3c")
            
        self.log_text.delete(1.0, tk.END)
        for line in result['log']:
            self.log_text.insert(tk.END, line + "\n")

    def draw_cyk_table(self, result):
        self.canvas.delete("all")
        tokens = result['tokens']
        table = result['table']
        n = len(tokens)
        if n == 0: return

        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        
        # Ukuran dinamis
        box_size = min(w // (n + 1), (h - 100) // (n + 1), 80)
        start_x = (w - (n * box_size)) / 2
        start_y = h - 80

        for length_idx in range(n):
            current_y = start_y - (length_idx * box_size)
            for start_idx in range(n - length_idx):
                # Posisi Piramida (Segitiga)
                current_x = start_x + (start_idx * box_size) + (length_idx * (box_size / 2))
                
                content = table[length_idx][start_idx]
                text_content = "\n".join(list(content)) # Pakai newline agar rapi jika banyak
                
                # Pewarnaan
                fill_color = "white"
                if length_idx == n-1 and "S" in content:
                    fill_color = "#2ecc71" # Hijau jika S sampai puncak
                elif content:
                    fill_color = "#3498db" # Biru untuk penggabungan yang berhasil
                
                # Gambar Kotak
                self.canvas.create_rectangle(
                    current_x, current_y, current_x + box_size, current_y - box_size,
                    fill=fill_color, outline="#2c3e50", width=2
                )
                
                # Simbol Non-Terminal
                self.canvas.create_text(
                    current_x + box_size/2, current_y - box_size/2,
                    text=text_content, font=("Arial", 8, "bold"), justify=tk.CENTER
                )
                
                # Label Kata di bawah piramida
                if length_idx == 0:
                    self.canvas.create_text(
                        current_x + box_size/2, current_y + 20,
                        text=tokens[start_idx], font=("Arial", 10, "italic", "bold")
                    )