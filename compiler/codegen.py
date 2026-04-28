class CodeGenerator:
    def __init__(self, ast):
        self.ast = ast

    def generate(self):

        t = self.ast.get("type", "").lower()

        # ADD
        if t == "add":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
sum = 0

sum = a + b

print("Sum is", sum)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    int sum = 0;

    sum = a + b;

    printf("Sum is %d", sum);
    return 0;
}}
'''.strip()

        # SUBTRACTION
        elif t == "sub":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
result = 0

result = a - b

print("Difference is", result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    int result = 0;

    result = a - b;

    printf("Difference is %d", result);
    return 0;
}}
'''.strip()

        # MULTIPLICATION
        elif t == "mul":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
result = 0

result = a * b

print("Product is", result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    int result = 0;

    result = a * b;

    printf("Product is %d", result);
    return 0;
}}
'''.strip()

        # DIVISION
        elif t == "div":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
result = 0

result = a / b

print("Division is", result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    float result = 0;

    result = (float)a / b;

    printf("Division is %f", result);
    return 0;
}}
'''.strip()

        # EVEN / ODD
        elif t == "even_odd":
            n = self.ast["n"]

            py = f"""
n = {n}

if n % 2 == 0:
    result = "Even"
else:
    result = "Odd"

print(result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int n = {n};

    if(n % 2 == 0)
        printf("Even");
    else
        printf("Odd");

    return 0;
}}
'''.strip()

        # FACTORIAL
        elif t == "factorial":
            n = self.ast["n"]

            py = f"""
n = {n}
fact = 1

for i in range(1, n+1):
    fact = fact * i

print(fact)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int n = {n};
    int fact = 1;

    for(int i = 1; i <= n; i++)
        fact = fact * i;

    printf("%d", fact);
    return 0;
}}
'''.strip()

        # PRIME
        elif t == "prime":
            n = self.ast["n"]

            py = f"""
n = {n}
flag = True

if n <= 1:
    flag = False

for i in range(2, int(n**0.5)+1):
    if n % i == 0:
        flag = False
        break

if flag:
    print("Prime")
else:
    print("Not Prime")
""".strip()

            c = f'''
#include <stdio.h>
#include <math.h>
int main() {{
    int n = {n};
    int flag = 1;

    if(n <= 1)
        flag = 0;

    for(int i = 2; i <= sqrt(n); i++) {{
        if(n % i == 0) {{
            flag = 0;
            break;
        }}
    }}

    if(flag)
        printf("Prime");
    else
        printf("Not Prime");

    return 0;
}}
'''.strip()

        # PALINDROME
        elif t == "palindrome":
            s = self.ast["s"]

            py = f"""
s = "{s}"

if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
""".strip()

            c = f'''
#include <stdio.h>
#include <string.h>
int main() {{
    char s[] = "{s}";
    int len = strlen(s);
    int flag = 1;

    for(int i = 0; i < len/2; i++) {{
        if(s[i] != s[len-i-1]) {{
            flag = 0;
            break;
        }}
    }}

    if(flag)
        printf("Palindrome");
    else
        printf("Not Palindrome");

    return 0;
}}
'''.strip()

        # POWER
        elif t == "power":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
result = 0

result = a ** b

print(result)
""".strip()

            c = f'''
#include <stdio.h>
#include <math.h>
int main() {{
    int a = {a};
    int b = {b};
    int result = 0;

    result = (int)pow(a, b);

    printf("%d", result);
    return 0;
}}
'''.strip()

        # MAX
        elif t == "max":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
result = 0

if a > b:
    result = a
else:
    result = b

print(result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    int result = 0;

    if(a > b)
        result = a;
    else
        result = b;

    printf("%d", result);
    return 0;
}}
'''.strip()

        # MIN
        elif t == "min":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}
result = 0

if a < b:
    result = a
else:
    result = b

print(result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    int result = 0;

    if(a < b)
        result = a;
    else
        result = b;

    printf("%d", result);
    return 0;
}}
'''.strip()

        # SWAP
        elif t == "swap":
            a = self.ast["a"]
            b = self.ast["b"]

            py = f"""
a = {a}
b = {b}

temp = a
a = b
b = temp

print(a, b)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int a = {a};
    int b = {b};
    int temp;

    temp = a;
    a = b;
    b = temp;

    printf("%d %d", a, b);
    return 0;
}}
'''.strip()

        
        
            ...

        # 🔥 ADD HERE (NEW FEATURE)
        elif t == "even_loop":
            var = self.ast["var"]
            start = self.ast["start"]
            end = self.ast["end"]

            py = f"""
for {var} in range({start}, {int(end)+1}):
    if {var} % 2 == 0:
        print({var})
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    for(int {var} = {start}; {var} <= {end}; {var}++) {{
        if({var} % 2 == 0) {{
            printf("%d\\n", {var});
        }}
    }}
    return 0;
}}
'''.strip()

        
            ...

        # CONST (kept but structured)
        elif t == "const":
            val = self.ast["value"]

            py = f"""
result = 0

result = {val}

print("Result is", result)
""".strip()

            c = f'''
#include <stdio.h>
int main() {{
    int result = 0;

    result = {val};

    printf("Result is %d", result);
    return 0;
}}
'''.strip()

        else:
            py = "Not implemented"
            c = "Not implemented"

        return py, c