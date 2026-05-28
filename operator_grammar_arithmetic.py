"""
Arithmetic Operator Grammar Parser - For +, *, /, - Operators
Handles grammars like: E -> E + E | E * E | a | b | c
"""

class ArithmeticOperatorGrammarParser:
    def __init__(self):
        self.grammar = {}
        self.precedence = {}
        self.parsing_table = {}
        self.terminals = set()
        self.non_terminals = set()
        self.is_valid = False
    
    def add_grammar_rule(self, non_terminal, production):
        """Add a grammar rule"""
        if non_terminal not in self.grammar:
            self.grammar[non_terminal] = []
        self.grammar[non_terminal].append(production)
        self.non_terminals.add(non_terminal)
        
        # Extract terminals from production
        for symbol in production:
            if symbol not in self.non_terminals:
                self.terminals.add(symbol)
    
    def set_precedence(self, operator, precedence_level):
        """Set operator precedence for terminals only"""
        if operator not in self.non_terminals:
            self.precedence[operator] = precedence_level
            self.terminals.add(operator)
    
    def validate_grammar(self):
        """Validate if the grammar is valid"""
        print("\n" + "="*80)
        print("VALIDATING ARITHMETIC OPERATOR GRAMMAR")
        print("="*80)
        
        errors = []
        
        # Check 1: No two consecutive non-terminals
        print("\n[Check 1] Verifying no two consecutive non-terminals...")
        for non_terminal, productions in self.grammar.items():
            for prod in productions:
                for i in range(len(prod) - 1):
                    if prod[i] in self.non_terminals and prod[i+1] in self.non_terminals:
                        errors.append(f"  [FAIL] Rule '{non_terminal} -> {' '.join(prod)}' has consecutive non-terminals")
        
        if not errors:
            print("  [OK] No consecutive non-terminals found")
        
        # Check 2: No empty productions
        print("\n[Check 2] Verifying no empty productions...")
        empty_found = False
        for non_terminal, productions in self.grammar.items():
            for prod in productions:
                if len(prod) == 0:
                    errors.append(f"  [FAIL] Rule '{non_terminal}' has empty production")
                    empty_found = True
        
        if not empty_found:
            print("  [OK] No empty productions found")
        
        # Check 3: All terminals have precedence defined
        print("\n[Check 3] Verifying all terminals have precedence defined...")
        undefined = self.terminals - set(self.precedence.keys())
        
        if undefined:
            for term in undefined:
                errors.append(f"  [FAIL] Terminal '{term}' has no precedence defined")
        else:
            print("  [OK] All terminals have precedence defined")
        
        # Check 4: Grammar has at least one rule
        print("\n[Check 4] Verifying grammar has at least one rule...")
        if not self.grammar:
            errors.append("  [FAIL] Grammar has no rules")
        else:
            print(f"  [OK] Grammar has {len(self.grammar)} non-terminal(s)")
        
        # Check 5: Start symbol exists
        print("\n[Check 5] Verifying start symbol exists...")
        start_symbols = ['S', 'E']
        has_start = any(sym in self.grammar for sym in start_symbols)
        
        if not has_start:
            errors.append("  [FAIL] Start symbol not found (expected S or E)")
        else:
            start_sym = next(sym for sym in start_symbols if sym in self.grammar)
            print(f"  [OK] Start symbol '{start_sym}' found")
        
        print("\n" + "="*80)
        
        if errors:
            print("\n[FAIL] GRAMMAR VALIDATION FAILED")
            for error in errors:
                print(error)
            print("\n" + "="*80)
            self.is_valid = False
            return False
        else:
            print("\n[OK] GRAMMAR VALIDATION SUCCESSFUL")
            print("="*80)
            self.is_valid = True
            return True
    
    def build_parsing_table(self):
        """Build the parsing table"""
        if not self.is_valid:
            print("\nError: Cannot build table for invalid grammar")
            return False
        
        self.parsing_table = {}
        
        # Add non-terminals with lowest precedence
        min_prec = min(self.precedence.values()) if self.precedence else 0
        non_terminal_prec = min_prec - 100
        
        for nt in self.non_terminals:
            self.precedence[nt] = non_terminal_prec
        
        # Add $ with lowest precedence
        self.precedence["$"] = min_prec - 200
        
        # Build table
        all_symbols = self.terminals | self.non_terminals | {"$"}
        
        for left in all_symbols:
            for right in all_symbols:
                left_prec = self.precedence.get(left, 0)
                right_prec = self.precedence.get(right, 0)
                
                if left_prec > right_prec:
                    self.parsing_table[(left, right)] = '>'
                elif left_prec < right_prec:
                    self.parsing_table[(left, right)] = '<'
                else:
                    # Same precedence - check if both are operators
                    # For operators (+, -, *, /), use left-associative (>)
                    # For non-terminals and other symbols, use =
                    if left in ['+', '-', '*', '/'] and right in ['+', '-', '*', '/']:
                        self.parsing_table[(left, right)] = '>'
                    else:
                        self.parsing_table[(left, right)] = '='
        
        return True
    
    def parse(self, input_string):
        """Parse input string using recursive descent"""
        if not input_string:
            return False
        
        # Validate input
        for char in input_string:
            if char not in self.terminals and char not in ['(', ')']:
                return False
        
        # Try to parse using recursive descent
        self.input_string = input_string
        self.pos = 0
        
        try:
            if self._parse_E() and self.pos == len(input_string):
                return True
        except:
            pass
        
        return False
    
    def _parse_E(self):
        """Parse E -> E + E | E * E | a | b | c | (E)"""
        # Try to parse a term first
        if not self._parse_T():
            return False
        
        # Try to parse operators and more terms
        while self.pos < len(self.input_string):
            if self.input_string[self.pos] in ['+', '*', '/']:
                self.pos += 1
                if not self._parse_T():
                    return False
            else:
                break
        
        return True
    
    def _parse_T(self):
        """Parse T -> a | b | c | (E)"""
        if self.pos >= len(self.input_string):
            return False
        
        char = self.input_string[self.pos]
        
        # Try terminal
        if char in ['a', 'b', 'c']:
            self.pos += 1
            return True
        
        # Try parenthesized expression
        if char == '(':
            self.pos += 1
            if self._parse_E():
                if self.pos < len(self.input_string) and self.input_string[self.pos] == ')':
                    self.pos += 1
                    return True
            return False
        
        return False
    

