"""
TINY Language Compiler - Complete Compiler Design Project
Part A: Syntax Analyzer with Recursive Descent Parsing
Part B: Recursive Descent Parser Visualization (FIXED)
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional, Tuple, Dict


class TokenType(Enum):
    """Token types for TINY language"""
    IF = "if"
    THEN = "then"
    ELSE = "else"
    END = "end"
    REPEAT = "repeat"
    UNTIL = "until"
    READ = "read"
    WRITE = "write"
    ASSIGN = ":="
    PLUS = "+"
    MINUS = "-"
    MULT = "*"
    DIV = "/"
    LT = "<"
    GT = ">"
    EQ = "="
    LE = "<="
    GE = ">="
    LPAREN = "("
    RPAREN = ")"
    SEMICOLON = ";"
    NUMBER = "NUMBER"
    ID = "ID"
    EOF = "EOF"


@dataclass
class Token:
    """Represents a token"""
    type: TokenType
    value: str
    line: int
    column: int
    index: int


class Lexer:
    """Lexical analyzer for TINY language"""
    
    KEYWORDS = {
        'if': TokenType.IF, 'then': TokenType.THEN, 'else': TokenType.ELSE,
        'end': TokenType.END, 'repeat': TokenType.REPEAT, 'until': TokenType.UNTIL,
        'read': TokenType.READ, 'write': TokenType.WRITE,
    }
    
    def __init__(self, text: str):
        self.text = text
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
        self.token_index = 0
    
    def tokenize(self) -> List[Token]:
        """Tokenize input text"""
        while self.pos < len(self.text):
            self._skip_whitespace_and_comments()
            if self.pos >= len(self.text):
                break
            
            char = self.text[self.pos]
            
            if char.isdigit():
                self._read_number()
            elif char.isalpha():
                self._read_identifier()
            elif char == ':' and self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                self.tokens.append(Token(TokenType.ASSIGN, ':=', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 2
                self.column += 2
            elif char == '+':
                self.tokens.append(Token(TokenType.PLUS, '+', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == '-':
                self.tokens.append(Token(TokenType.MINUS, '-', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == '*':
                self.tokens.append(Token(TokenType.MULT, '*', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == '/':
                self.tokens.append(Token(TokenType.DIV, '/', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == '<':
                if self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                    self.tokens.append(Token(TokenType.LE, '<=', self.line, self.column, self.token_index))
                    self.token_index += 1
                    self.pos += 2
                    self.column += 2
                else:
                    self.tokens.append(Token(TokenType.LT, '<', self.line, self.column, self.token_index))
                    self.token_index += 1
                    self.pos += 1
                    self.column += 1
            elif char == '>':
                if self.pos + 1 < len(self.text) and self.text[self.pos + 1] == '=':
                    self.tokens.append(Token(TokenType.GE, '>=', self.line, self.column, self.token_index))
                    self.token_index += 1
                    self.pos += 2
                    self.column += 2
                else:
                    self.tokens.append(Token(TokenType.GT, '>', self.line, self.column, self.token_index))
                    self.token_index += 1
                    self.pos += 1
                    self.column += 1
            elif char == '=':
                self.tokens.append(Token(TokenType.EQ, '=', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == '(':
                self.tokens.append(Token(TokenType.LPAREN, '(', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == ')':
                self.tokens.append(Token(TokenType.RPAREN, ')', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            elif char == ';':
                self.tokens.append(Token(TokenType.SEMICOLON, ';', self.line, self.column, self.token_index))
                self.token_index += 1
                self.pos += 1
                self.column += 1
            else:
                self.pos += 1
                self.column += 1
        
        self.tokens.append(Token(TokenType.EOF, '', self.line, self.column, self.token_index))
        return self.tokens
    
    def _skip_whitespace_and_comments(self):
        """Skip whitespace and comments"""
        while self.pos < len(self.text):
            if self.text[self.pos].isspace():
                if self.text[self.pos] == '\n':
                    self.line += 1
                    self.column = 1
                else:
                    self.column += 1
                self.pos += 1
            elif self.pos + 1 < len(self.text) and self.text[self.pos:self.pos+2] == '/*':
                self.pos += 2
                while self.pos + 1 < len(self.text):
                    if self.text[self.pos:self.pos+2] == '*/':
                        self.pos += 2
                        break
                    if self.text[self.pos] == '\n':
                        self.line += 1
                        self.column = 1
                    else:
                        self.column += 1
                    self.pos += 1
            else:
                break
    
    def _read_number(self):
        """Read a number token"""
        start_pos = self.pos
        start_col = self.column
        while self.pos < len(self.text) and self.text[self.pos].isdigit():
            self.pos += 1
            self.column += 1
        value = self.text[start_pos:self.pos]
        self.tokens.append(Token(TokenType.NUMBER, value, self.line, start_col, self.token_index))
        self.token_index += 1
    
    def _read_identifier(self):
        """Read an identifier or keyword"""
        start_pos = self.pos
        start_col = self.column
        while self.pos < len(self.text) and (self.text[self.pos].isalnum() or self.text[self.pos] == '_'):
            self.pos += 1
            self.column += 1
        value = self.text[start_pos:self.pos]
        token_type = self.KEYWORDS.get(value, TokenType.ID)
        self.tokens.append(Token(token_type, value, self.line, start_col, self.token_index))
        self.token_index += 1


class ParseNode:
    """Node in parse tree"""
    def __init__(self, name: str, value: str = ""):
        self.name = name
        self.value = value
        self.children: List[ParseNode] = []
    
    def add_child(self, child):
        self.children.append(child)
    
    def to_string(self, indent: int = 0) -> str:
        """Convert tree to string representation"""
        result = "  " * indent + f"{self.name}"
        if self.value:
            result += f" : '{self.value}'"
        result += "\n"
        for child in self.children:
            result += child.to_string(indent + 1)
        return result


class VisualizationParser:
    """Parser that visualizes Recursive Descent Parsing step-by-step"""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.errors: List[Dict] = []
        self.parse_tree: Optional[ParseNode] = None
        self.visualization_steps: List[str] = []
        self.depth = 0
    
    def parse(self) -> Tuple[bool, List[Dict], Optional[ParseNode], List[str]]:
        """Parse and generate visualization"""
        # CLEAR old state
        self.visualization_steps = []
        self.depth = 0
        self.pos = 0
        self.errors = []
        self.parse_tree = None
        
        try:
            self.parse_tree = self._program()
            return len(self.errors) == 0, self.errors, self.parse_tree, self.visualization_steps
        except Exception as e:
            if not self.errors:
                self.errors.append({
                    'message': str(e),
                    'line': self._current_token().line,
                    'column': self._current_token().column,
                    'token_index': self._current_token().index,
                    'token': self._current_token().value,
                    'expected': 'valid expression'
                })
            return False, self.errors, self.parse_tree, self.visualization_steps
    
    def _log(self, message: str, is_entry: bool = False):
        """Log a parsing step"""
        indent = "│   " * self.depth
        if is_entry:
            self.visualization_steps.append(f"{indent}→ {message}")
        else:
            self.visualization_steps.append(f"{indent}← {message}")
    
    def _current_token(self) -> Token:
        """Get current token"""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]
    
    def _advance(self):
        """Move to next token"""
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
    
    def _consume(self, token_type: TokenType, expected: str) -> bool:
        """Consume a token"""
        token = self._current_token()
        if token.type == token_type:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✓ match({token_type.value}) → '{token.value}'")
            self._advance()
            return True
        
        indent = "│   " * self.depth
        self.visualization_steps.append(f"{indent}├─ ✗ Expected {expected}, got '{token.value}'")
        self.errors.append({
            'message': f"Expected '{expected}' but got '{token.value}'",
            'line': token.line,
            'column': token.column,
            'token_index': token.index,
            'token': token.value,
            'expected': expected
        })
        return False
    
    def _program(self) -> ParseNode:
        """program → assign_stmt"""
        self._log("program()", is_entry=True)
        self.depth += 1
        
        node = ParseNode("program")
        node.add_child(self._assign_stmt())
        
        self.depth -= 1
        self._log("program()", is_entry=False)
        return node
    
    def _assign_stmt(self) -> ParseNode:
        """assign_stmt → ID := expression"""
        self._log("assign_stmt()", is_entry=True)
        self.depth += 1
        
        node = ParseNode("assign_stmt")
        
        # Match ID
        token = self._current_token()
        if token.type == TokenType.ID:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✓ match(ID) → '{token.value}'")
            node.add_child(ParseNode("ID", token.value))
            self._advance()
        else:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✗ Expected ID, got '{token.value}'")
            self.errors.append({
                'message': f"Expected identifier but got '{token.value}'",
                'line': token.line,
                'column': token.column,
                'token_index': token.index,
                'token': token.value,
                'expected': 'identifier'
            })
        
        # Match :=
        self._consume(TokenType.ASSIGN, ":=")
        
        # Parse expression
        indent = "│   " * self.depth
        self.visualization_steps.append(f"{indent}└─ expression()")
        node.add_child(self._expression())
        
        self.depth -= 1
        self._log("assign_stmt()", is_entry=False)
        return node
    
    def _expression(self) -> ParseNode:
        """expression → term {(+ | -) term}"""
        self._log("expression()", is_entry=True)
        self.depth += 1
        
        node = ParseNode("expression")
        node.add_child(self._term())
        
        while self._current_token().type in (TokenType.PLUS, TokenType.MINUS):
            op = self._current_token().value
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ operator('{op}')")
            self._advance()
            node.add_child(ParseNode("op", op))
            node.add_child(self._term())
        
        self.depth -= 1
        self._log("expression()", is_entry=False)
        return node
    
    def _term(self) -> ParseNode:
        """term → factor {(* | /) factor}"""
        self._log("term()", is_entry=True)
        self.depth += 1
        
        node = ParseNode("term")
        node.add_child(self._factor())
        
        while self._current_token().type in (TokenType.MULT, TokenType.DIV):
            op = self._current_token().value
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ operator('{op}')")
            self._advance()
            node.add_child(ParseNode("op", op))
            node.add_child(self._factor())
        
        self.depth -= 1
        self._log("term()", is_entry=False)
        return node
    
    def _factor(self) -> ParseNode:
        """factor → (expression) | NUMBER | ID"""
        self._log("factor()", is_entry=True)
        self.depth += 1
        
        node = ParseNode("factor")
        token = self._current_token()
        
        if token.type == TokenType.LPAREN:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✓ match(LPAREN) → '('")
            self._advance()
            node.add_child(self._expression())
            self._consume(TokenType.RPAREN, ")")
        elif token.type == TokenType.NUMBER:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✓ match(NUMBER) → '{token.value}'")
            node.add_child(ParseNode("NUMBER", token.value))
            self._advance()
        elif token.type == TokenType.ID:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✓ match(ID) → '{token.value}'")
            node.add_child(ParseNode("ID", token.value))
            self._advance()
        else:
            indent = "│   " * self.depth
            self.visualization_steps.append(f"{indent}├─ ✗ Expected factor, got '{token.value}'")
            self.errors.append({
                'message': f"Expected factor but got '{token.value}'",
                'line': token.line,
                'column': token.column,
                'token_index': token.index,
                'token': token.value,
                'expected': 'number, identifier, or expression in parentheses'
            })
        
        self.depth -= 1
        self._log("factor()", is_entry=False)
        return node



class Parser:
    """Recursive descent parser for TINY language (Part A - unchanged)"""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.errors: List[Dict] = []
        self.parse_tree: Optional[ParseNode] = None
    
    def parse(self) -> Tuple[bool, List[Dict], Optional[ParseNode]]:
        """Parse the token stream"""
        try:
            self.parse_tree = self._program()
            return len(self.errors) == 0, self.errors, self.parse_tree
        except Exception as e:
            if not self.errors:
                self.errors.append({
                    'message': str(e),
                    'line': self._current_token().line,
                    'column': self._current_token().column,
                    'token_index': self._current_token().index,
                    'token': self._current_token().value,
                    'expected': 'valid statement'
                })
            return False, self.errors, self.parse_tree
    
    def _current_token(self) -> Token:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]
    
    def _peek_token(self, offset: int = 1) -> Token:
        pos = self.pos + offset
        if pos < len(self.tokens):
            return self.tokens[pos]
        return self.tokens[-1]
    
    def _advance(self):
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
    
    def _consume(self, token_type: TokenType, expected: str) -> bool:
        if self._current_token().type == token_type:
            self._advance()
            return True
        
        token = self._current_token()
        self.errors.append({
            'message': f"Syntax Error: Expected '{expected}' but got '{token.value}'",
            'line': token.line,
            'column': token.column,
            'token_index': token.index,
            'token': token.value,
            'expected': expected
        })
        return False
    
    def _program(self) -> ParseNode:
        node = ParseNode("program")
        node.add_child(self._statement_list())
        
        if self._current_token().type != TokenType.EOF:
            self.errors.append({
                'message': f"Syntax Error: Expected EOF but got '{self._current_token().value}'",
                'line': self._current_token().line,
                'column': self._current_token().column,
                'token_index': self._current_token().index,
                'token': self._current_token().value,
                'expected': 'EOF'
            })
        
        return node
    
    def _statement_list(self) -> ParseNode:
        """statement_list → statement {; statement}
        IMPORTANT: Last statement before END or UNTIL should NOT have ;
        """
        node = ParseNode("statement_list")
        
        if self._current_token().type == TokenType.EOF:
            return node
        
        node.add_child(self._statement())
        
        while self._current_token().type == TokenType.SEMICOLON:
            if self._peek_token().type in (TokenType.END, TokenType.UNTIL, TokenType.EOF):
                break
            
            self._advance()
            if self._current_token().type not in (TokenType.END, TokenType.UNTIL, TokenType.EOF):
                node.add_child(self._statement())
        
        return node
    
    def _statement(self) -> ParseNode:
        token = self._current_token()
        
        if token.type == TokenType.IF:
            return self._if_stmt()
        elif token.type == TokenType.REPEAT:
            return self._repeat_stmt()
        elif token.type == TokenType.READ:
            return self._read_stmt()
        elif token.type == TokenType.WRITE:
            return self._write_stmt()
        elif token.type == TokenType.ID:
            return self._assign_stmt()
        else:
            self.errors.append({
                'message': f"Syntax Error: Unexpected token '{token.value}'",
                'line': token.line,
                'column': token.column,
                'token_index': token.index,
                'token': token.value,
                'expected': 'statement (if, repeat, read, write, or assignment)'
            })
            return ParseNode("error")
    
    def _if_stmt(self) -> ParseNode:
        node = ParseNode("if_stmt")
        self._consume(TokenType.IF, "if")
        node.add_child(self._condition())
        self._consume(TokenType.THEN, "then")
        node.add_child(self._statement_list())
        
        if self._current_token().type == TokenType.ELSE:
            self._advance()
            node.add_child(self._statement_list())
        
        self._consume(TokenType.END, "end")
        return node
    
    def _repeat_stmt(self) -> ParseNode:
        node = ParseNode("repeat_stmt")
        self._consume(TokenType.REPEAT, "repeat")
        node.add_child(self._statement_list())
        self._consume(TokenType.UNTIL, "until")
        node.add_child(self._condition())
        return node
    
    def _assign_stmt(self) -> ParseNode:
        node = ParseNode("assign_stmt")
        token = self._current_token()
        node.add_child(ParseNode("ID", token.value))
        self._advance()
        self._consume(TokenType.ASSIGN, ":=")
        node.add_child(self._expression())
        return node
    
    def _read_stmt(self) -> ParseNode:
        node = ParseNode("read_stmt")
        self._consume(TokenType.READ, "read")
        token = self._current_token()
        node.add_child(ParseNode("ID", token.value))
        self._advance()
        return node
    
    def _write_stmt(self) -> ParseNode:
        node = ParseNode("write_stmt")
        self._consume(TokenType.WRITE, "write")
        node.add_child(self._expression())
        return node
    
    def _condition(self) -> ParseNode:
        node = ParseNode("condition")
        node.add_child(self._expression())
        
        if self._current_token().type in (TokenType.LT, TokenType.GT, TokenType.EQ, TokenType.LE, TokenType.GE):
            op = self._current_token().value
            self._advance()
            node.add_child(ParseNode("op", op))
            node.add_child(self._expression())
        else:
            self.errors.append({
                'message': f"Syntax Error: Expected comparison operator but got '{self._current_token().value}'",
                'line': self._current_token().line,
                'column': self._current_token().column,
                'token_index': self._current_token().index,
                'token': self._current_token().value,
                'expected': 'comparison operator (< > = <= >=)'
            })
        
        return node
    
    def _expression(self) -> ParseNode:
        node = ParseNode("expression")
        node.add_child(self._term())
        
        while self._current_token().type in (TokenType.PLUS, TokenType.MINUS):
            op = self._current_token().value
            self._advance()
            node.add_child(ParseNode("op", op))
            node.add_child(self._term())
        
        return node
    
    def _term(self) -> ParseNode:
        node = ParseNode("term")
        node.add_child(self._factor())
        
        while self._current_token().type in (TokenType.MULT, TokenType.DIV):
            op = self._current_token().value
            self._advance()
            node.add_child(ParseNode("op", op))
            node.add_child(self._factor())
        
        return node
    
    def _factor(self) -> ParseNode:
        node = ParseNode("factor")
        token = self._current_token()
        
        if token.type == TokenType.LPAREN:
            self._advance()
            node.add_child(self._expression())
            self._consume(TokenType.RPAREN, ")")
        elif token.type == TokenType.NUMBER:
            node.add_child(ParseNode("NUMBER", token.value))
            self._advance()
        elif token.type == TokenType.ID:
            node.add_child(ParseNode("ID", token.value))
            self._advance()
        else:
            self.errors.append({
                'message': f"Syntax Error: Expected factor but got '{token.value}'",
                'line': token.line,
                'column': token.column,
                'token_index': token.index,
                'token': token.value,
                'expected': 'number, identifier, or expression in parentheses'
            })
        
        return node



class CompilerUI:
    """Complete Compiler Design UI"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("TINY Language Compiler - Compiler Design Project")
        self.root.geometry("1600x1000")
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.create_part_a_tab()
        self.create_part_b_tab()
        self.create_help_tab()
    
    def create_part_a_tab(self):
        """Create Part A: Syntax Analyzer tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Part A: Syntax Analyzer")
        
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(toolbar, text="Load Example", command=self.load_example_a).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Clear", command=self.clear_input_a).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Analyze", command=self.analyze_syntax).pack(side=tk.LEFT, padx=2)
        
        content = ttk.PanedWindow(frame, orient=tk.HORIZONTAL)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left_frame = ttk.LabelFrame(content, text="TINY Program Input", padding=5)
        content.add(left_frame, weight=1)
        
        self.input_a = scrolledtext.ScrolledText(left_frame, font=("Courier", 10), wrap=tk.WORD, height=30)
        self.input_a.pack(fill=tk.BOTH, expand=True)
        
        right_frame = ttk.LabelFrame(content, text="Analysis Results", padding=5)
        content.add(right_frame, weight=1)
        
        self.status_a = tk.Label(right_frame, text="Status: Ready", font=("Arial", 10, "bold"), fg="blue")
        self.status_a.pack(anchor=tk.W, pady=5)
        
        self.result_a = scrolledtext.ScrolledText(right_frame, font=("Courier", 9), wrap=tk.WORD, height=15, state=tk.DISABLED)
        self.result_a.pack(fill=tk.BOTH, expand=True, pady=5)
        
        ttk.Label(right_frame, text="Parse Tree:", font=("Arial", 9, "bold")).pack(anchor=tk.W)
        self.tree_a = scrolledtext.ScrolledText(right_frame, font=("Courier", 8), wrap=tk.WORD, height=10, state=tk.DISABLED)
        self.tree_a.pack(fill=tk.BOTH, expand=True)
    
    def create_part_b_tab(self):
        """Create Part B: Recursive Descent Visualization tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Part B: RD Visualization")
        
        toolbar = ttk.Frame(frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(toolbar, text="Expression:", font=("Arial", 10)).pack(side=tk.LEFT, padx=5)
        self.expr_input = ttk.Entry(toolbar, font=("Courier", 10), width=40)
        self.expr_input.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        ttk.Button(toolbar, text="Visualize", command=self.visualize_rd).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Clear", command=self.clear_input_b).pack(side=tk.LEFT, padx=2)
        
        content = ttk.PanedWindow(frame, orient=tk.HORIZONTAL)
        content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        left_frame = ttk.LabelFrame(content, text="Recursive Descent Trace", padding=5)
        content.add(left_frame, weight=1)
        
        self.viz_b = scrolledtext.ScrolledText(left_frame, font=("Courier", 9), wrap=tk.WORD, state=tk.DISABLED)
        self.viz_b.pack(fill=tk.BOTH, expand=True)
        
        right_frame = ttk.LabelFrame(content, text="Parse Tree", padding=5)
        content.add(right_frame, weight=1)
        
        self.tree_b = scrolledtext.ScrolledText(right_frame, font=("Courier", 8), wrap=tk.WORD, state=tk.DISABLED)
        self.tree_b.pack(fill=tk.BOTH, expand=True)
    
    def create_help_tab(self):
        """Create Help tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Help & Grammar")
        
        help_text = scrolledtext.ScrolledText(frame, font=("Courier", 9), wrap=tk.WORD)
        help_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        help_content = """TINY LANGUAGE COMPILER - COMPLETE GUIDE
========================================

PART A: SYNTAX ANALYZER
=======================
Analyzes TINY programs for syntax errors using Recursive Descent Parsing.

PART B: RECURSIVE DESCENT VISUALIZATION
========================================
Visualizes how Recursive Descent Parsing works for expressions.

Enter expressions like:
- a := b
- a := b + c
- a := b * c / d
- a := (b + c) * d
- x := y + z * a - b

TINY LANGUAGE GRAMMAR
=====================

program → statement_list
statement_list → statement {; statement}
statement → if_stmt | repeat_stmt | assign_stmt | read_stmt | write_stmt

if_stmt → if condition then statement_list [else statement_list] end
repeat_stmt → repeat statement_list until condition
assign_stmt → ID := expression
read_stmt → read ID
write_stmt → write expression

condition → expression comparison_op expression
expression → term {(+ | -) term}
term → factor {(* | /) factor}
factor → (expression) | NUMBER | ID

KEYWORDS
========
if, then, else, end, repeat, until, read, write

OPERATORS
=========
Arithmetic: + - * /
Relational: < > = <= >=
Assignment: :=

SEMICOLON RULES (IMPORTANT!)
============================
- Semicolon is a SEPARATOR, not a terminator
- Last statement before 'end' or 'until' should NOT have ;
- Statements followed by another statement MUST have ;

VALID EXAMPLE
=============
read x;
fact := 1;
repeat
  fact := fact * x;
  x := x - 1
until x = 0;
write fact

NOTICE: No semicolon after "x := x - 1" (last statement before until)
NOTICE: No semicolon after "write fact" (last statement in program)
"""
        
        help_text.insert(tk.END, help_content)
        help_text.config(state=tk.DISABLED)
    
    def load_example_a(self):
        """Load example TINY program - NO SEMICOLON before end/until"""
        example = """read x;
fact := 1;
repeat
  fact := fact * x;
  x := x - 1
until x = 0;
write fact"""
        self.input_a.delete(1.0, tk.END)
        self.input_a.insert(tk.END, example)
    
    def clear_input_a(self):
        """Clear input A"""
        self.input_a.delete(1.0, tk.END)
        self.status_a.config(text="Status: Ready", fg="blue")
        self.result_a.config(state=tk.NORMAL)
        self.result_a.delete(1.0, tk.END)
        self.result_a.config(state=tk.DISABLED)
        self.tree_a.config(state=tk.NORMAL)
        self.tree_a.delete(1.0, tk.END)
        self.tree_a.config(state=tk.DISABLED)
    
    def analyze_syntax(self):
        """Analyze TINY program syntax"""
        code = self.input_a.get(1.0, tk.END).strip()
        
        if not code:
            messagebox.showwarning("Warning", "Enter a TINY program first")
            return
        
        lexer = Lexer(code)
        tokens = lexer.tokenize()
        
        parser = Parser(tokens)
        success, errors, tree = parser.parse()
        
        if success:
            self.status_a.config(text="Status: ✓ Program Accepted", fg="green")
        else:
            self.status_a.config(text="Status: ✗ Syntax Errors Found", fg="red")
        
        self.result_a.config(state=tk.NORMAL)
        self.result_a.delete(1.0, tk.END)
        
        if success:
            output = "✓ PROGRAM ACCEPTED\n"
            output += "=" * 60 + "\n\n"
            output += "The program is syntactically correct!\n"
        else:
            output = "✗ SYNTAX ERRORS FOUND\n"
            output += "=" * 60 + "\n\n"
            output += f"Total Errors: {len(errors)}\n\n"
            
            for i, error in enumerate(errors, 1):
                output += f"Error {i}:\n"
                output += f"  Message: {error['message']}\n"
                output += f"  Line: {error['line']}\n"
                output += f"  Column: {error['column']}\n"
                output += f"  Token Index: {error['token_index']}\n"
                output += f"  Token: '{error['token']}'\n"
                output += f"  Expected: {error['expected']}\n\n"
        
        self.result_a.insert(tk.END, output)
        self.result_a.config(state=tk.DISABLED)
        
        self.tree_a.config(state=tk.NORMAL)
        self.tree_a.delete(1.0, tk.END)
        
        if tree:
            self.tree_a.insert(tk.END, tree.to_string())
        
        self.tree_a.config(state=tk.DISABLED)
    
    def clear_input_b(self):
        """Clear input B"""
        self.expr_input.delete(0, tk.END)
        self.viz_b.config(state=tk.NORMAL)
        self.viz_b.delete(1.0, tk.END)
        self.viz_b.config(state=tk.DISABLED)
        self.tree_b.config(state=tk.NORMAL)
        self.tree_b.delete(1.0, tk.END)
        self.tree_b.config(state=tk.DISABLED)
    
    def visualize_rd(self):
        """Visualize Recursive Descent parsing - FIXED"""
        expr = self.expr_input.get().strip()
        
        if not expr:
            messagebox.showwarning("Warning", "Enter an expression first")
            return
        
        # Create assignment statement
        code = expr + ";"
        
        # Tokenize
        lexer = Lexer(code)
        tokens = lexer.tokenize()
        
        # Parse with visualization
        parser = VisualizationParser(tokens)
        success, errors, tree, viz_steps = parser.parse()
        
        # Display visualization - ALWAYS CLEAR FIRST
        self.viz_b.config(state=tk.NORMAL)
        self.viz_b.delete(1.0, tk.END)
        
        output = "RECURSIVE DESCENT PARSING VISUALIZATION\n"
        output += "=" * 70 + "\n\n"
        output += f"Expression: {expr}\n"
        output += f"Status: {'✓ SUCCESS' if success else '✗ FAILED'}\n\n"
        
        output += "Tokens:\n"
        output += "-" * 70 + "\n"
        for token in tokens:
            if token.type != TokenType.EOF:
                output += f"  [{token.index}] {token.type.value:10} = '{token.value}'\n"
        
        output += "\n" + "=" * 70 + "\n"
        output += "PARSING TRACE (Recursive Descent)\n"
        output += "=" * 70 + "\n\n"
        
        for step in viz_steps:
            output += step + "\n"
        
        if errors:
            output += "\n" + "=" * 70 + "\n"
            output += "ERRORS\n"
            output += "=" * 70 + "\n\n"
            for error in errors:
                output += f"✗ {error['message']}\n"
                output += f"  At token: '{error['token']}' (index {error['token_index']})\n"
                output += f"  Expected: {error['expected']}\n\n"
        
        self.viz_b.insert(tk.END, output)
        self.viz_b.config(state=tk.DISABLED)
        
        # Display parse tree - ALWAYS CLEAR FIRST
        self.tree_b.config(state=tk.NORMAL)
        self.tree_b.delete(1.0, tk.END)
        
        if tree:
            self.tree_b.insert(tk.END, tree.to_string())
        else:
            self.tree_b.insert(tk.END, "Parse failed - see trace for errors")
        
        self.tree_b.config(state=tk.DISABLED)


def main():
    """Main entry point"""
    root = tk.Tk()
    app = CompilerUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
