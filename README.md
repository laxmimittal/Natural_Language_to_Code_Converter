# Natural Language to Code Converter

A Flask web app that turns simple English instructions into Python code and shows each compiler stage along the way.

## Features

- Lexical, syntax (LL(1) parser) and semantic analysis
- AST, intermediate code, optimization and target code generation
- Runs the generated code
- Supports tasks such as arithmetic, maximum/minimum, power, swap, factorial, prime, even/odd and palindrome

## Tech Stack

Python, Flask, HTML, CSS, JavaScript

## Getting Started

```bash
git clone https://github.com/laxmimittal/Natural_Language_to_Code_Converter.git
cd Natural_Language_to_Code_Converter
pip install flask
python app.py
# open http://127.0.0.1:5000
```

> The app executes generated code and runs in debug mode, so use it locally only.

## Author

[laxmimittal](https://github.com/laxmimittal)
