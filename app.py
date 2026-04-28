from flask import Flask, render_template, request, redirect, url_for, session
from markupsafe import Markup
import subprocess
import tempfile
import os
import re

from compiler.lexer import Lexer
from compiler.parser import LL1Parser
from compiler.semantic import SemanticAnalyzer
from compiler.ast_builder import ASTBuilder
from compiler.intermediate import IntermediateGenerator
from compiler.codegen import CodeGenerator
from compiler.grammar import Grammar
from compiler.grammar_engine import GrammarEngine
from compiler.symbol_table import SymbolTable
from compiler.optimizer import Optimizer


# PIPELINE

PIPELINE_STEPS = [
    ("Input", "/"),
    ("Lexical", "/lexical"),
    ("Syntax", "/syntax"),
    ("Semantic", "/semantic"),
    ("AST", "/ast"),
    ("Intermediate", "/intermediate"),
    ("Optimization", "/optimization"),
    ("Target", "/target"),
    ("Execute", "/execute")
]

STEP_INDEX = {route: i for i, (_, route) in enumerate(PIPELINE_STEPS)}

app = Flask(__name__)
app.secret_key = "visioncoders_secret"


# ==========================================================
# INTENT CONFIG (NEW)
# ==========================================================

INTENT_CONFIG = {
    "add": {"keywords": ["add", "sum"], "inputs": 2},
    "sub": {"keywords": ["subtract", "minus"], "inputs": 2},
    "mul": {"keywords": ["multiply", "product"], "inputs": 2},
    "div": {"keywords": ["divide"], "inputs": 2},
    "max": {"keywords": ["maximum", "largest"], "inputs": 2},
    "min": {"keywords": ["minimum", "smallest"], "inputs": 2},
    "power": {"keywords": ["power"], "inputs": 2},
    "swap": {"keywords": ["swap"], "inputs": 2},

    "factorial": {"keywords": ["factorial"], "inputs": 1},
    "prime": {"keywords": ["prime"], "inputs": 1},
    "even_odd": {"keywords": ["even", "odd"], "inputs": 1},
    "palindrome": {"keywords": ["palindrome"], "inputs": 1},

    "repeat": {"keywords": ["repeat"], "inputs": 2},
    "even_range": {"keywords": ["even numbers between"], "inputs": 2}
}


# GLOBAL CONTEXT

@app.context_processor
def inject_pipeline():
    return dict(pipeline_steps=PIPELINE_STEPS, step_index=STEP_INDEX)


# EXECUTION

def execute_python(code):

    if not code:
        return "⚠ No code available"

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:
            f.write(code.encode())
            temp = f.name

        result = subprocess.run(
            ["python", temp],
            capture_output=True,
            text=True,
            timeout=5
        )

        os.remove(temp)

        if result.stderr:
            return result.stderr

        return result.stdout or "✅ Executed"

    except Exception as e:
        return str(e)


# VALIDATION 

def validate_instruction(instr):

    w = instr.split()

    if not w:
        return "Empty input"

    cmd = w[0]

    if cmd in ["add", "sub", "mul", "div", "max", "min", "swap", "power"]:
        if len(w) != 4:
            return f"Syntax Error: {cmd} a and b"

    elif cmd in ["factorial", "prime", "even_odd"]:
        if len(w) != 2:
            return f"Syntax Error: {cmd} n"

    elif cmd == "palindrome":
        if len(w) != 2:
            return "Syntax Error: palindrome word"

    elif cmd == "repeat":
        if len(w) < 4:
            return "Syntax Error: repeat n print word"
        
    elif cmd == "for":
        # expected: for i 1 to 10 print even i
        if len(w) != 8:
            return "Syntax Error: for i start to end print even i"

    return None


# NLP HELPERS

def detect_intent(text):
    text = text.lower()

    # 🔥 PRIORITY (VERY IMPORTANT)
    if "even numbers between" in text:
        return "even_range"

    for intent, data in INTENT_CONFIG.items():
        for kw in data["keywords"]:
            if kw in text:
                return intent

    return None


def extract_numbers(text):
    return list(map(int, re.findall(r'\d+', text)))


def extract_word(text):

    keywords = {
        "add", "sub", "mul", "div",
        "factorial", "prime", "repeat",
        "print", "even", "odd", "even_odd",
        "palindrome", "max", "min", "swap", "power"
    }

    words = re.findall(r'[a-zA-Z]+', text)

    # remove keywords
    filtered = [w for w in words if w not in keywords]

    return filtered[-1] if filtered else ""

def build_instruction(intent, nums, word):

    # TWO NUMBER PROGRAMS
    if intent in ["add", "sub", "mul", "div", "max", "min", "swap", "power"]:
        if len(nums) < 2:
            return None
        return f"{intent} {nums[0]} and {nums[1]}"

    # SINGLE NUMBER PROGRAMS
    elif intent in ["factorial", "prime", "even_odd"]:
        # 🔥 FIX: support both nums and value field
        if len(nums) >= 1:
            return f"{intent} {nums[0]}"
        elif word.isdigit():
            return f"{intent} {word}"
        else:
            return None

    # PALINDROME 
    elif intent == "palindrome":
        if not word:
            return None
        return f"palindrome {word}"

    # REPEAT
    elif intent == "repeat":
        if len(nums) >= 1 and word:
            return f"repeat {nums[0]} print {word}"
        return None
        # 🔥 EVEN RANGE LOOP (NEW FEATURE)
    elif intent == "even_range":
        if len(nums) >= 2:
            return f"for i {nums[0]} to {nums[1]} print even i"
        return None

    return None

# TREE RENDER

def render_tree(node):

    if not node:
        return ""

    html = "<ul><li>" + str(node.get("node", ""))

    for c in node.get("children", []):
        html += render_tree(c)

    html += "</li></ul>"

    return Markup(html)


app.jinja_env.globals.update(render_tree=render_tree)


# AST → D3

def convert_ast_to_d3(node):

    if not node:
        return {}

    return {
        "name": str(node.get("node", "")),
        "children": [convert_ast_to_d3(c) for c in node.get("children", [])]
    }


# ROUTES

@app.route("/")
def input_page():
    session.clear()
    return render_template("input.html")


@app.route("/process", methods=["POST"])
def process():

    intent = request.form.get("intent")

    #  FOLLOW-UP (SECOND STEP) → DIRECT EXECUTION
    if intent:
        num1 = request.form.get("num1")
        num2 = request.form.get("num2")
        value = request.form.get("value")

        nums = []

        try:
            if num1:
                nums.append(int(num1))
            if num2:
                nums.append(int(num2))
        except:
            return render_template("execution.html", output="Invalid number input")

        word = value.strip() if value else ""

        # DIRECT BUILD (NO RECHECK)
        user_input = build_instruction(intent, nums, word)

        if not user_input:
            return render_template("execution.html", output="Invalid or missing input")

    #  NORMAL INPUT (FIRST STEP)
    else:
        raw = request.form.get("instruction", "")
        intent = detect_intent(raw)

        if not intent:
            return render_template("execution.html", output="Could not understand instruction")

        nums = extract_numbers(raw)
        word = extract_word(raw)

        required = INTENT_CONFIG[intent]["inputs"]

        #  ASK FOR INPUT IF MISSING
        if intent == "palindrome":
            if not word or word == "hello":
                return render_template("input.html", followup=True, intent=intent, required=required)

        elif intent in ["factorial", "prime", "even_odd"]:
            if len(nums) < 1:
                return render_template("input.html", followup=True, intent=intent, required=required)

        else:
            if len(nums) < required:
                return render_template("input.html", followup=True, intent=intent, required=required)

        # build if already complete
        user_input = build_instruction(intent, nums, word)

    #  VALIDATION
    err = validate_instruction(user_input)
    if err:
        return render_template("execution.html", output=err)

    #  COMPILER PIPELINE 
    try:
        #lexer = Lexer(user_input)
        lexer = Lexer(user_input)
        tokens_with_type = lexer.tokenize()      # for UI
        tokens = lexer.get_token_values()        # for parser

        parser = LL1Parser(tokens)
        import copy

        ast, steps = parser.parse()

        original_ast = copy.deepcopy(ast)

        semantic = SemanticAnalyzer(ast)
        semantic.check()

        session["symbol_table"] = getattr(semantic.symbol_table, "table", {})

        ast_tree = ASTBuilder(ast).build()
        ast_d3 = convert_ast_to_d3(ast_tree)

        ir = IntermediateGenerator(original_ast).generate()

        optimized_ast = Optimizer(original_ast).optimize()


        py, c = CodeGenerator(original_ast).generate()
        session.update({
            "tokens": tokens_with_type,
            "ast": ast,
            "steps": steps,
            "ast_tree": ast_tree,
            "ast_d3": ast_d3,
            "ir": ir,
            "optimized_ast": optimized_ast,
            "python": py,
            "c": c
        })

        return redirect("/lexical")

    except Exception as e:
        return render_template("execution.html", output=str(e))

# PHASE PAGES 

@app.route("/lexical")
def lexical_page():
    return render_template("lexical.html", tokens=session.get("tokens", []))


@app.route("/syntax")
def syntax_page():
    return render_template("syntax.html", ast=session.get("ast"))


@app.route("/semantic")
def semantic_page():
    return render_template(
        "semantic.html",
        ast=session.get("ast"),
        symbol_table=session.get("symbol_table", {})
    )


@app.route("/ast")
def ast_page():
    return render_template(
        "ast.html",
        tree=session.get("ast_tree"),
        ast_data=session.get("ast_d3")
    )


@app.route("/intermediate")
def intermediate_page():
    return render_template("intermediate.html", ir=session.get("ir", []))


@app.route("/optimization")
def optimization_page():
    return render_template(
        "optimization.html",
        optimized=session.get("optimized_ast"),
        ast=session.get("ast")
    )


@app.route("/target")
def target_page():
    return render_template(
        "target.html",
        python=session.get("python"),
        c=session.get("c")
    )


@app.route("/execute")
def execute_page():
    return render_template(
        "execution.html",
        output=execute_python(session.get("python"))
    )

@app.route("/parsing-trace")
def parsing_trace():
    return render_template(
        "parsing_trace.html",
        steps=session.get("steps", [])
    )
    
from compiler.grammar import Grammar   

@app.route("/grammar")
def grammar_page():

    g = Grammar()

    # 🔥 ONLY generate parsing table
    table = g.generate_parsing_table()

    # convert table for UI
    table_data = []

    headers = ["NT"] + g.terminals
    table_data.append(headers)

    for nt in g.non_terminals:
        row = [nt]
        for t in g.terminals:
            prod = g.parsing_table.get(nt, {}).get(t, "")
            row.append(" ".join(prod) if prod else "")
        table_data.append(row)

    return render_template(
        "grammar.html",
        table=table_data   # ❌ no first, follow
    )    

# RUN


if __name__ == "__main__":
    app.run(debug=True)