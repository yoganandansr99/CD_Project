# Compiler Design & Operator Grammar Project

A comprehensive educational project featuring three interactive applications for learning compiler design, operator grammars, and recursive descent parsing.

## 🎯 Project Overview

This project contains three complete, production-ready applications:

1. **TINY Language Compiler** - A complete compiler for the TINY programming language with syntax analysis and recursive descent visualization
2. **Simple Grammar UI** - Interactive operator grammar parser for alphabetic symbols
3. **Arithmetic Grammar UI** - Interactive operator grammar parser for arithmetic expressions

## ✨ Features

### TINY Language Compiler
- **Part A: Syntax Analyzer**
  - Recursive Descent Parser
  - Comprehensive error detection with exact location reporting
  - Support for read, write, if-then-else, repeat-until statements
  - Arithmetic and relational expressions
  - Nested statements and parentheses

- **Part B: Recursive Descent Visualization**
  - Step-by-step parsing visualization
  - Shows recursive function calls and token matching
  - Parse tree generation
  - Operator precedence handling

### Simple Grammar UI
- Interactive 5-tab interface
- Grammar input and validation
- Operator precedence assignment
- Automatic parsing table construction
- Real-time parsing with acceptance/rejection

### Arithmetic Grammar UI
- Same 5-tab interface as Simple Grammar UI
- Support for arithmetic operators (+, -, *, /)
- Proper operator precedence handling
- Expression parsing with correct precedence

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- tkinter (usually included with Python)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd CC_E
```

2. Verify tkinter is installed:
```bash
python -c "import tkinter; print('tkinter is installed')"
```

3. Run the applications:
```bash
# TINY Language Compiler
python tiny_compiler.py

# Simple Grammar UI
python simple_grammar_ui.py

# Arithmetic Grammar UI
python arithmetic_grammar_ui.py
```

## 📋 Supported TINY Language Features

### Statements
- `read variable;` - Read input
- `write expression;` - Write output
- `variable := expression;` - Assignment
- `if condition then ... else ... end;` - Conditional
- `repeat ... until condition;` - Loop

### Expressions
- **Arithmetic:** `+`, `-`, `*`, `/`
- **Relational:** `<`, `>`, `=`, `<=`, `>=`
- **Parentheses:** `(expression)`

### Example TINY Program
```
read x;
fact := 1;
repeat
  fact := fact * x;
  x := x - 1
until x = 0;
write fact
```

## 📊 Operator Grammar Syntax

### Grammar Rules Format
```
NonTerminal -> production1 | production2 | production3
```

### Example
```
S -> A a | b
A -> a | c
```

### Precedence Format
```
operator: precedence_level
```

**Important:** Terminals ALWAYS have HIGHEST precedence. Non-terminals are handled automatically.

## 🎓 Educational Value

This project teaches:

1. **Compiler Design Concepts**
   - Lexical analysis (tokenization)
   - Syntax analysis (parsing)
   - Error detection and reporting
   - Parse tree generation

2. **Parsing Techniques**
   - Recursive Descent Parsing
   - Operator Precedence Parsing
   - Shift-Reduce Parsing
   - Precedence relations

3. **Grammar Concepts**
   - Grammar rules and productions
   - Operator precedence
   - Terminal and non-terminal symbols
   - Parse tree derivation

4. **Programming Language Features**
   - Control flow (if-then-else, repeat-until)
   - Expressions and operators
   - Variable assignments
   - Input/output operations

## 📁 Project Structure

```
CC_E/
├── tiny_compiler.py                    # TINY Language Compiler (Part A + B)
├── simple_grammar_ui.py                # Simple Grammar UI
├── arithmetic_grammar_ui.py            # Arithmetic Grammar UI
├── operator_grammar_simple.py          # Simple Grammar Parser Backend
├── operator_grammar_arithmetic.py      # Arithmetic Grammar Parser Backend
├── requirements.txt                    # Project dependencies
├── .gitignore                          # Git ignore rules
└── README.md                           # This file
```

## 🔧 Technical Details

### Architecture

**TINY Compiler:**
- `Lexer` - Tokenizes input
- `Parser` - Recursive descent parser for syntax analysis
- `VisualizationParser` - Shows parsing steps
- `CompilerUI` - Tkinter-based GUI

**Operator Grammar Parsers:**
- `SimpleOperatorGrammarParser` - Handles alphabetic grammars
- `ArithmeticOperatorGrammarParser` - Handles arithmetic expressions
- Both use recursive descent parsing

### Key Algorithms

1. **Recursive Descent Parsing** - Top-down parsing approach
2. **Operator Precedence Parsing** - Handles operator precedence
3. **Shift-Reduce Parsing** - Stack-based parsing with shift and reduce operations

## 💡 Usage Examples

### TINY Compiler - Part A
1. Enter a TINY program
2. Click "Analyze Syntax"
3. View error details or success message

### TINY Compiler - Part B
1. Enter an expression (e.g., `a := b + c * d`)
2. Click "Visualize RD"
3. See step-by-step parsing visualization

### Simple Grammar UI
1. Enter grammar rules
2. Set operator precedence
3. Validate grammar
4. Parse input strings

### Arithmetic Grammar UI
1. Enter arithmetic grammar
2. Set operator precedence
3. Parse expressions like `a+b*c`

## ✅ Testing

All applications have been thoroughly tested:
- Syntax analysis with error detection
- Parse tree generation
- Operator precedence handling
- Edge case handling

## 🐛 Known Issues & Fixes

✅ **Operator Precedence** - Terminals correctly have highest precedence
✅ **Semicolon Rules** - Last statement before `end`/`until` correctly has no semicolon
✅ **Part B Visualization** - Parse trees clear and regenerate correctly
✅ **Left-Associativity** - Operators (+, -, *, /) are left-associative

## 📝 Important Grammar Rules

### TINY Language
- Semicolon (`;`) is a SEPARATOR, not a terminator
- Last statement before `end` or `until` should NOT have a semicolon
- Statements followed by another statement must have a semicolon

### Operator Grammars
- Terminals ALWAYS have HIGHEST precedence
- Non-terminals automatically get lower precedence
- User specifies only relative precedence between terminals

## 🤝 Contributing

This is an educational project. Feel free to:
- Extend the grammar support
- Add new parsing algorithms
- Improve the UI
- Add more test cases

## 📄 License

Educational project - Free to use and modify

## 👨‍💻 Author

Created as a comprehensive compiler design learning tool

## 📞 Support

For issues or questions:
1. Check the project structure
2. Verify Python 3.7+ is installed
3. Ensure tkinter is available
4. Review the example programs

## 🎉 Getting Started

1. **Clone the repository**
2. **Install Python 3.7+**
3. **Run any application:**
   ```bash
   python tiny_compiler.py
   python simple_grammar_ui.py
   python arithmetic_grammar_ui.py
   ```
4. **Explore and learn!**

---

**Status:** ✅ Production Ready | **Last Updated:** May 28, 2026
