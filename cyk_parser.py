import random
from grammar import CNF_GRAMMAR

class CYKParser:
    def __init__(self):
        self.grammar = CNF_GRAMMAR

    def tokenize(self, sentence):
        for punct in [".", "?", "!"]:
            sentence = sentence.replace(punct, f" {punct}")
            
        raw_tokens = sentence.strip().lower().split()
        return raw_tokens

    def parse(self, sentence):
        tokens = self.tokenize(sentence)
        n = len(tokens)
        
        if n == 0:
            return {"valid": False, "table": [], "tokens": [], "log": ["Empty input."]}

        # Inisialisasi tabel segitiga
        table = [[set() for _ in range(n)] for _ in range(n)]
        log = []

        log.append(f"--- STEP 1: Analyzing Individual Words (Terminals) ---")
        for j, token in enumerate(tokens):
            found_rule = False
            for lhs, rhs_list in self.grammar.items():
                # Cek apakah token ada di dalam list aturan (A -> 'a')
                if token in rhs_list:
                    table[0][j].add(lhs)
                    log.append(f"Position {j} ('{token}'): Match Rule {lhs} -> '{token}'")
                    found_rule = True
            
            if not found_rule:
                log.append(f"WARNING: Token '{token}' not recognized in lexicon.")

        log.append(f"\n--- STEP 2: Combining Substrings (CYK Algorithm) ---")
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                for k in range(i, j): 
                    left_cell = table[k - i][i]
                    right_cell = table[j - (k + 1)][k + 1]
                    
                    if not left_cell or not right_cell:
                        continue

                    for lhs, rhs_list in self.grammar.items():
                        for rhs in rhs_list:
                            # Cek aturan biner (A -> BC)
                            if isinstance(rhs, list) and len(rhs) == 2:
                                B, C = rhs[0], rhs[1]
                                if B in left_cell and C in right_cell:
                                    table[length - 1][i].add(lhs)
                                    word_span = f"'{' '.join(tokens[i:j+1])}'"
                                    log.append(f"L:{length} P:{i}: Derived {lhs} from [{B} + {C}] -> {word_span}")

        # Simbol S adalah penentu validitas di puncak piramida
        start_symbol = 'S'
        is_valid = start_symbol in table[n - 1][0]
        
        return {
            "valid": is_valid,
            "table": table,
            "tokens": tokens,
            "log": log
        }

    def generate_random_sentence(self):
        """Memulai generasi kalimat dari simbol Start 'S'"""
        return self._generate_from_symbol('S')

    def _generate_from_symbol(self, symbol):
        # Jika simbol tidak ada di grammar, asumsikan itu adalah kata terminal
        if symbol not in self.grammar:
            return symbol

        productions = self.grammar[symbol]
        
        # Ambil satu aturan secara acak
        choice = random.choice(productions)

        if isinstance(choice, str):
            # Jika hasilnya string (terminal), kembalikan langsung
            return choice
        else:
            # Jika hasilnya list (non-terminal), lakukan rekursi untuk setiap bagian
            parts = [self._generate_from_symbol(sym) for sym in choice]
            return " ".join(parts)