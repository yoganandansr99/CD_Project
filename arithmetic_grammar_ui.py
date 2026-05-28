"""
Arithmetic Operator Grammar UI - For +, -, *, / Operators
User inputs grammar, precedence, and strings to parse
Terminals always have HIGHEST precedence
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from operator_grammar_arithmetic import ArithmeticOperatorGrammarParser


class ArithmeticGrammarUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Arithmetic Operator Grammar Parser - UI")
        self.root.geometry("1400x900")
        
        self.parser = None
        
        style = ttk.Style()
        style.theme_use('clam')
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.create_grammar_tab()
        self.create_precedence_tab()
        self.create_validation_tab()
        self.create_parser_tab()
        self.create_help_tab()
    
    def create_grammar_tab(self):
        """Create grammar input tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Grammar Input")
        
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(toolbar, text="Clear", command=self.clear_grammar).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Load Example", command=self.load_example_grammar).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Next: Precedence", command=self.go_to_precedence).pack(side=tk.LEFT, padx=2)
        
        content = ttk.PanedWindow(frame, orient=tk.HORIZONTAL)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left_frame = ttk.LabelFrame(content, text="Grammar Rules", padding=5)
        content.add(left_frame, weight=1)
        
        ttk.Label(left_frame, text="Format: NonTerminal -> symbol1 symbol2 | symbol3", 
                 font=("Arial", 9)).pack(anchor=tk.W, pady=5)
        ttk.Label(left_frame, text="Example: S -> E", 
                 font=("Arial", 9)).pack(anchor=tk.W)
        ttk.Label(left_frame, text="         E -> E + E | E * E | a | b | c", 
                 font=("Arial", 9)).pack(anchor=tk.W)
        
        self.grammar_text = scrolledtext.ScrolledText(left_frame, height=20, width=50,
                                                      font=("Courier", 10), wrap=tk.WORD)
        self.grammar_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        right_frame = ttk.LabelFrame(content, text="Rules & Info", padding=5)
        content.add(right_frame, weight=1)
        
        info_text = scrolledtext.ScrolledText(right_frame, height=20, width=50,
                                             font=("Courier", 9), wrap=tk.WORD,
                                             state=tk.DISABLED)
        info_text.pack(fill=tk.BOTH, expand=True)
        
        info_content = """ARITHMETIC OPERATOR GRAMMAR
============================

For expressions with operators: +, -, *, /

EXAMPLE GRAMMAR
===============

S -> E
E -> E + E | E - E | E * E | E / E | a | b | c

TERMINALS: a, b, c, +, -, *, /
NON-TERMINALS: S, E

IMPORTANT:
==========
TERMINALS ALWAYS HAVE HIGHEST PRECEDENCE!

This means:
- All terminals (a, b, c, +, -, *, /)
  have highest precedence
- Non-terminals (S, E) have lower precedence
- You specify relative precedence between
  terminals

PRECEDENCE EXAMPLE
==================

+ 1  (lowest precedence among terminals)
- 1  (same as +)
* 2  (higher precedence)
/ 2  (same as *)
a 3  (highest among terminals)
b 3
c 3

NEXT STEPS
==========

1. Enter grammar rules
2. Click "Next: Precedence"
3. Enter operator precedence
4. Validate grammar
5. Build parsing table
6. Parse input strings
"""
        
        info_text.config(state=tk.NORMAL)
        info_text.insert(tk.END, info_content)
        info_text.config(state=tk.DISABLED)
    
    def create_precedence_tab(self):
        """Create precedence input tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Precedence Input")
        
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(toolbar, text="Back: Grammar", command=self.go_to_grammar).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Next: Validate", command=self.go_to_validation).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Clear", command=self.clear_precedence).pack(side=tk.LEFT, padx=2)
        
        content = ttk.PanedWindow(frame, orient=tk.HORIZONTAL)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left_frame = ttk.LabelFrame(content, text="Operator Precedence", padding=5)
        content.add(left_frame, weight=1)
        
        ttk.Label(left_frame, text="Enter precedence for each terminal:", 
                 font=("Arial", 9)).pack(anchor=tk.W, pady=5)
        ttk.Label(left_frame, text="Format: operator level", 
                 font=("Arial", 9)).pack(anchor=tk.W)
        
        self.precedence_text = scrolledtext.ScrolledText(left_frame, height=15, width=40,
                                                         font=("Courier", 10), wrap=tk.WORD)
        self.precedence_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        right_frame = ttk.LabelFrame(content, text="Precedence Info", padding=5)
        content.add(right_frame, weight=1)
        
        info_text = scrolledtext.ScrolledText(right_frame, height=20, width=50,
                                             font=("Courier", 9), wrap=tk.WORD,
                                             state=tk.DISABLED)
        info_text.pack(fill=tk.BOTH, expand=True)
        
        info_content = """PRECEDENCE LEVELS
==================

IMPORTANT:
==========
TERMINALS ALWAYS HAVE HIGHEST PRECEDENCE!

This means:
- All terminals get precedence higher than
  any non-terminal
- You only specify relative precedence
  between terminals
- Non-terminals automatically get lower
  precedence

EXAMPLE
=======

If you enter:
  + 1
  - 1
  * 2
  / 2
  a 3
  b 3
  c 3

The system will assign:
  a : 3 (terminal)
  b : 3 (terminal)
  c : 3 (terminal)
  * : 2 (terminal)
  / : 2 (terminal)
  + : 1 (terminal)
  - : 1 (terminal)
  S : -99 (non-terminal - LOWEST)
  E : -99 (non-terminal - LOWEST)

PRECEDENCE RULES
================

Higher number = Lower precedence
(binds less tightly)

Example:
  + 1  (lowest precedence)
  * 2  (higher precedence)
  a 3  (highest precedence)

WORKFLOW
========

1. Enter precedence for terminals
2. Click "Next: Validate"
3. System validates grammar
4. Build parsing table
5. Parse input strings
"""
        
        info_text.config(state=tk.NORMAL)
        info_text.insert(tk.END, info_content)
        info_text.config(state=tk.DISABLED)
    
    def create_validation_tab(self):
        """Create validation and table tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Validation & Table")
        
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(toolbar, text="Back: Precedence", command=self.go_to_precedence).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Validate Grammar", command=self.validate_grammar).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Build Table", command=self.build_table).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Next: Parser", command=self.go_to_parser).pack(side=tk.LEFT, padx=2)
        
        content = ttk.PanedWindow(frame, orient=tk.HORIZONTAL)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left_frame = ttk.LabelFrame(content, text="Validation Results", padding=5)
        content.add(left_frame, weight=1)
        
        self.validation_text = scrolledtext.ScrolledText(left_frame, height=25, width=50,
                                                        font=("Courier", 9), wrap=tk.WORD,
                                                        state=tk.DISABLED)
        self.validation_text.pack(fill=tk.BOTH, expand=True)
        
        right_frame = ttk.LabelFrame(content, text="Precedence Table", padding=5)
        content.add(right_frame, weight=1)
        
        self.table_text = scrolledtext.ScrolledText(right_frame, height=25, width=50,
                                                   font=("Courier", 8), wrap=tk.WORD,
                                                   state=tk.DISABLED)
        self.table_text.pack(fill=tk.BOTH, expand=True)
    
    def create_parser_tab(self):
        """Create parser tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Parser")
        
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(toolbar, text="Input String:").pack(side=tk.LEFT, padx=5)
        self.parser_input = ttk.Entry(toolbar, width=40, font=("Courier", 10))
        self.parser_input.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        ttk.Button(toolbar, text="Parse", command=self.parse_input).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Clear", command=self.clear_parser).pack(side=tk.LEFT, padx=2)
        
        content = ttk.PanedWindow(frame, orient=tk.HORIZONTAL)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left_frame = ttk.LabelFrame(content, text="Grammar & Precedence", padding=5)
        content.add(left_frame, weight=1)
        
        self.grammar_info_text = scrolledtext.ScrolledText(left_frame, height=25, width=50,
                                                          font=("Courier", 9), wrap=tk.WORD,
                                                          state=tk.DISABLED)
        self.grammar_info_text.pack(fill=tk.BOTH, expand=True)
        
        right_frame = ttk.LabelFrame(content, text="Parse Results", padding=5)
        content.add(right_frame, weight=1)
        
        self.parse_result_text = scrolledtext.ScrolledText(right_frame, height=25, width=50,
                                                          font=("Courier", 9), wrap=tk.WORD,
                                                          state=tk.DISABLED)
        self.parse_result_text.pack(fill=tk.BOTH, expand=True)
    
    def create_help_tab(self):
        """Create help tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Help")
        
        help_text = scrolledtext.ScrolledText(frame, font=("Courier", 9), wrap=tk.WORD)
        help_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        help_content = """ARITHMETIC OPERATOR GRAMMAR PARSER - HELP
==========================================

OPERATOR GRAMMAR RULES
======================
1. No two consecutive non-terminals
2. No empty productions
3. All terminals must have precedence

KEY FEATURE: TERMINALS ALWAYS HAVE HIGHEST PRECEDENCE!
- Non-terminals automatically get lower precedence
- You only specify relative precedence between terminals

EXAMPLE GRAMMAR
===============
S -> E
E -> E + E | E * E | a | b | c

WORKFLOW
========
1. Grammar Input: Enter rules (NonTerminal -> symbol1 | symbol2)
2. Precedence Input: Enter levels (operator level)
3. Validation & Table: Click "Validate Grammar" then "Build Table"
4. Parser: Enter input string and click "Parse"

PRECEDENCE LEVELS
=================
- Higher number = Lower precedence (binds less tightly)
- Lower number = Higher precedence (binds more tightly)

Example:
  + 1  (lowest precedence)
  * 2  (higher precedence)
  a 3  (highest precedence)

PARSING TABLE SYMBOLS
=====================
- '<' = Shift (left has lower precedence)
- '>' = Reduce (left has higher precedence)
- '=' = Equal precedence

COMMON ERRORS
=============
1. Consecutive non-terminals: E -> E E + (INVALID)
2. Empty production: E -> (INVALID)
3. Undefined precedence: terminal '+' has no level
4. Invalid symbols in input string

TIPS
====
- Non-terminals: uppercase (S, E)
- Terminals: lowercase (a, b, c) or operators (+, -, *, /)
- Use spaces to separate symbols
- Use | to separate productions
- Terminals always have highest precedence

For detailed guide, see UI_GUIDE.md
"""
        
        help_text.insert(tk.END, help_content)
        help_text.config(state=tk.DISABLED)
    
    def clear_grammar(self):
        self.grammar_text.delete(1.0, tk.END)
    
    def load_example_grammar(self):
        example = """S -> E
E -> E + E | E - E | E * E | E / E | a | b | c"""
        self.grammar_text.delete(1.0, tk.END)
        self.grammar_text.insert(tk.END, example)
    
    def clear_precedence(self):
        self.precedence_text.delete(1.0, tk.END)
    
    def go_to_grammar(self):
        self.notebook.select(0)
    
    def go_to_precedence(self):
        grammar_text = self.grammar_text.get(1.0, tk.END).strip()
        if not grammar_text:
            messagebox.showwarning("Warning", "Please enter grammar rules first")
            return
        
        self.parser = ArithmeticOperatorGrammarParser()
        
        try:
            for line in grammar_text.split('\n'):
                line = line.strip()
                if not line or '->' not in line:
                    continue
                
                parts = line.split('->')
                non_terminal = parts[0].strip()
                productions_str = parts[1].strip()
                
                productions = [p.strip().split() for p in productions_str.split('|')]
                
                for production in productions:
                    if production:
                        self.parser.add_grammar_rule(non_terminal, production)
            
            self.parser.terminals = self.parser.terminals - self.parser.non_terminals
            
            terminals_str = ", ".join(sorted(self.parser.terminals))
            messagebox.showinfo("Grammar Parsed", 
                              f"Terminals: {terminals_str}\n\nNow enter precedence for each terminal")
            
            self.notebook.select(1)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to parse grammar: {e}")
    
    def go_to_validation(self):
        self.notebook.select(2)
    
    def go_to_parser(self):
        if not self.parser or not self.parser.is_valid:
            messagebox.showwarning("Warning", "Validate grammar first")
            return
        
        self.update_grammar_info()
        self.notebook.select(3)
    
    def validate_grammar(self):
        if not self.parser:
            messagebox.showwarning("Warning", "Parse grammar first")
            return
        
        prec_text = self.precedence_text.get(1.0, tk.END).strip()
        if prec_text:
            try:
                import re
                prec_text = re.sub(r'([a-zA-Z+\-*/])(\d)', r'\1 \2', prec_text)
                prec_text = prec_text.replace('\n', ' ')
                
                tokens = prec_text.split()
                i = 0
                while i < len(tokens):
                    if i + 1 < len(tokens):
                        try:
                            operator = tokens[i]
                            level = int(tokens[i + 1])
                            
                            if operator in self.parser.terminals:
                                self.parser.set_precedence(operator, level)
                            
                            i += 2
                        except ValueError:
                            i += 1
                    else:
                        i += 1
            except Exception as e:
                messagebox.showerror("Error", f"Failed to parse precedence: {e}")
                return
        
        self.validation_text.config(state=tk.NORMAL)
        self.validation_text.delete(1.0, tk.END)
        
        errors = []
        
        for non_terminal, productions in self.parser.grammar.items():
            for prod in productions:
                for i in range(len(prod) - 1):
                    if prod[i] in self.parser.non_terminals and prod[i+1] in self.parser.non_terminals:
                        errors.append(f"Rule '{non_terminal} -> {' '.join(prod)}' has consecutive non-terminals")
        
        for non_terminal, productions in self.parser.grammar.items():
            for prod in productions:
                if len(prod) == 0:
                    errors.append(f"Rule '{non_terminal}' has empty production")
        
        undefined_terminals = self.parser.terminals - set(self.parser.precedence.keys())
        if undefined_terminals:
            for term in undefined_terminals:
                errors.append(f"Terminal '{term}' has no precedence defined")
        
        if not self.parser.grammar:
            errors.append("Grammar has no rules")
        
        if 'S' not in self.parser.grammar:
            errors.append("Start symbol 'S' not found in grammar")
        
        is_valid = len(errors) == 0
        self.parser.is_valid = is_valid
        
        result_text = "VALIDATION RESULTS\n" + "=" * 70 + "\n\n"
        result_text += f"Status: {'[OK] VALID' if is_valid else '[FAIL] INVALID'}\n\n"
        
        result_text += "Grammar Rules:\n"
        for nt, prods in sorted(self.parser.grammar.items()):
            for i, prod in enumerate(prods):
                prod_str = " ".join(prod)
                if i == 0:
                    result_text += f"  {nt} -> {prod_str}\n"
                else:
                    result_text += f"       | {prod_str}\n"
        
        result_text += f"\nTerminals: {', '.join(sorted(self.parser.terminals))}\n"
        result_text += f"Non-Terminals: {', '.join(sorted(self.parser.non_terminals))}\n"
        
        result_text += f"\nPrecedence Defined:\n"
        for term in sorted(self.parser.terminals):
            if term in self.parser.precedence:
                result_text += f"  {term}: {self.parser.precedence[term]}\n"
            else:
                result_text += f"  {term}: NOT DEFINED\n"
        
        if errors:
            result_text += "\nValidation Errors:\n"
            for error in errors:
                result_text += f"  [FAIL] {error}\n"
        else:
            result_text += "\n[OK] All validation checks passed!\n"
        
        self.validation_text.insert(tk.END, result_text)
        self.validation_text.config(state=tk.DISABLED)
        
        if is_valid:
            messagebox.showinfo("Success", "Grammar is valid!")
        else:
            messagebox.showwarning("Invalid", "Grammar has validation errors")
    
    def build_table(self):
        if not self.parser or not self.parser.is_valid:
            messagebox.showwarning("Warning", "Validate grammar first")
            return
        
        try:
            self.parser.build_parsing_table()
            
            self.table_text.config(state=tk.NORMAL)
            self.table_text.delete(1.0, tk.END)
            
            table_text = "OPERATOR PRECEDENCE TABLE\n" + "=" * 70 + "\n\n"
            
            all_symbols_with_prec = [(sym, self.parser.precedence[sym]) 
                                    for sym in self.parser.precedence.keys()]
            all_symbols_with_prec.sort(key=lambda x: x[1], reverse=True)
            
            table_text += "Precedence Levels (Decreasing):\n" + "-" * 70 + "\n"
            for symbol, prec in all_symbols_with_prec:
                sym_type = "NT" if symbol in self.parser.non_terminals else "T"
                table_text += f"  {symbol:3} : {prec:4} ({sym_type})\n"
            
            table_text += "\n" + "-" * 70 + "\nPrecedence Relations (Terminals Only):\n" + "-" * 70 + "\n"
            
            # Only include terminals in the table
            sorted_symbols = [sym for sym, _ in all_symbols_with_prec 
                            if sym not in self.parser.non_terminals]
            
            table_text += "     "
            for op in sorted_symbols:
                table_text += f" {op:3}"
            table_text += "\n"
            
            for left in sorted_symbols:
                table_text += f" {left:3} "
                for right in sorted_symbols:
                    relation = self.parser.parsing_table.get((left, right), '?')
                    table_text += f" {relation:3}"
                table_text += "\n"
            
            table_text += "\n" + "-" * 70 + "\n"
            table_text += "Relations: < = Shift, > = Reduce, = = Equal\n"
            table_text += "\nNOTE: TERMINALS ALWAYS HAVE HIGHEST PRECEDENCE!\n"
            
            self.table_text.insert(tk.END, table_text)
            self.table_text.config(state=tk.DISABLED)
            
            messagebox.showinfo("Success", "Parsing table built successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to build table: {e}")
    
    def update_grammar_info(self):
        self.grammar_info_text.config(state=tk.NORMAL)
        self.grammar_info_text.delete(1.0, tk.END)
        
        info_text = "GRAMMAR INFORMATION\n" + "=" * 70 + "\n\n"
        
        info_text += "Grammar Rules:\n"
        for nt, prods in sorted(self.parser.grammar.items()):
            for i, prod in enumerate(prods):
                prod_str = " ".join(prod)
                if i == 0:
                    info_text += f"  {nt} -> {prod_str}\n"
                else:
                    info_text += f"       | {prod_str}\n"
        
        info_text += f"\nTerminals: {', '.join(sorted(self.parser.terminals))}\n"
        info_text += f"Non-Terminals: {', '.join(sorted(self.parser.non_terminals))}\n"
        
        info_text += "\nPrecedence Levels:\n"
        all_symbols_with_prec = [(sym, self.parser.precedence[sym]) 
                                for sym in self.parser.precedence.keys()]
        all_symbols_with_prec.sort(key=lambda x: x[1], reverse=True)
        
        for symbol, prec in all_symbols_with_prec:
            sym_type = "Terminal" if symbol in self.parser.terminals else "Non-Terminal"
            info_text += f"  {symbol:3} : {prec:4} ({sym_type})\n"
        
        info_text += "\nNOTE: TERMINALS ALWAYS HAVE HIGHEST PRECEDENCE!\n"
        
        self.grammar_info_text.insert(tk.END, info_text)
        self.grammar_info_text.config(state=tk.DISABLED)
    
    def parse_input(self):
        if not self.parser or not self.parser.is_valid:
            messagebox.showwarning("Warning", "Validate grammar first")
            return
        
        input_str = self.parser_input.get().strip()
        if not input_str:
            messagebox.showwarning("Warning", "Enter input string")
            return
        
        try:
            result = self.parser.parse(input_str)
            
            self.parse_result_text.config(state=tk.NORMAL)
            self.parse_result_text.delete(1.0, tk.END)
            
            result_text = "PARSE RESULT\n" + "=" * 70 + "\n\n"
            result_text += f"Input: {input_str}\n"
            result_text += f"Status: {'[OK] ACCEPTED' if result else '[FAIL] REJECTED'}\n\n"
            
            if result:
                result_text += "The input string can be parsed by this grammar.\n"
            else:
                result_text += "The input string cannot be parsed by this grammar.\n"
            
            result_text += "\nValid Terminals: " + ", ".join(sorted(self.parser.terminals))
            
            self.parse_result_text.insert(tk.END, result_text)
            self.parse_result_text.config(state=tk.DISABLED)
        except Exception as e:
            messagebox.showerror("Error", f"Parse failed: {e}")
    
    def clear_parser(self):
        self.parser_input.delete(0, tk.END)
        self.parse_result_text.config(state=tk.NORMAL)
        self.parse_result_text.delete(1.0, tk.END)
        self.parse_result_text.config(state=tk.DISABLED)


def main():
    root = tk.Tk()
    app = ArithmeticGrammarUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
