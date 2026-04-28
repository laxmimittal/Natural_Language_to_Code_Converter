function generateCode() {
let input = document.getElementById("nlInput").value;

```
let code = "";

if (input.includes("sum")) {
    code = "a = int(input())\nb = int(input())\nprint(a+b)";
} else if (input.includes("palindrome")) {
    code = "s = input()\nprint(s == s[::-1])";
} else {
    code = "# Not recognized";
}

document.getElementById("generatedCode").textContent = code;
```

}

function resetInput() {
document.getElementById("nlInput").value = "";
}
