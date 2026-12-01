# VSW-lang
A custom, beginner-friendly scripting language built by VSW.
# VSW-lang

**VSW-lang** is an all-in-one UI, styling, and scripting language created by **codex6767** that compiles `.vsw` files directly into interactive web apps.

## Syntax Guide

### 1. Comments (`</-->...<-->`)
Add single-line or multi-line comments anywhere in your file:
```text
</--> Hello, World! This line is ignored by the compiler <-->
```

### 2. Elements (`{tag}...{(tag)}`)
Create buttons, headings, and text—with optional classes using `name="..."`:
```text
{btn}Hello, world!{(btn)}
{btn name="btn"}Styled Button{(btn}
{title}My VSW App{(title)}
{text}Built with VSW-Lang{(text)}
```

### 3. Quick Inline Styling (`(target) <property> value>`)
Style `body`, `btn`, or any custom class name in one line:
```text
(body) <background> #050714>
(btn) <box-shadow> 1px 1px 5px 5px blue>
```

### 4. CSS Blocks (`{CSS}...{(CSS)}`)
Write full CSS stylesheets, hover effects, and `@keyframes` animations:
```text
{CSS}
/* put your CSS here! */
.btn:hover {
  transform: scale(1.06);
}
{(CSS)}
```

### 5. JavaScript (`{JS}...{(JS)}`)
Embed live JavaScript anywhere in your `.vsw` file:
```text
{JS}
// put your js here!
console.log("Hello from VSW-Lang!");
{(JS)}
```

## How to Run & Edit
1. Download `vsw.py` and `hello,world!.vsw`.
2. Open `hello,world!.vsw` in any text or code editor to edit your code.
3. Run the compiler in your terminal:
   ```bash
   python vsw.py "hello,world!.vsw"
   ```
