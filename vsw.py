import sys
import re
import webbrowser
import os

if len(sys.argv) < 2:
    print('Usage: python vsw.py "hello,world!.vsw"')
    sys.exit(1)

filename = sys.argv.pop(1)

with open(filename, "r", encoding="utf-8") as f:
    code = f.read()

# 1. Remove VSW-Lang comments: </--> ... <-->
code = re.sub(r"</-->.*?<-->", "", code, flags=re.DOTALL)

# 2. Extract {JS} ... {(JS)} blocks
js_blocks = []
def extract_js(match):
    js_blocks.append(match.group(1).strip())
    return ""

code = re.sub(r"\{JS\}(.*?)\{\(JS\)\}", extract_js, code, flags=re.DOTALL)

# 3. Extract {CSS} ... {(CSS)} blocks
css_blocks = []
def extract_css_block(match):
    css_blocks.append(match.group(1).strip())
    return ""

code = re.sub(r"\{CSS\}(.*?)\{\(CSS\)\}", extract_css_block, code, flags=re.DOTALL)

# 4. Extract Inline Styling Rules: (target) <property> value>
css_rules = []
def extract_css(match):
    target = match.group(1).strip()
    prop = match.group(2).strip()
    val = match.group(3).strip()

    if target == "body":
        selector = "body"
    elif target == "btn":
        selector = "button, .btn"
    else:
        selector = f".{target}"

    css_rules.append(f"{selector} {{ {prop}: {val}; }}")
    return ""

code = re.sub(r"\(([^)]+)\)\s*<([^>]+)>\s*([^>]+)>", extract_css, code)

# 5. Extract UI Elements: {btn}, {title}, {text}
html_elements = []
for line in code.splitlines():
    line = line.strip()
    if not line:
        continue

    btn_match = re.match(r'^\{btn(?:\s+name="([^"]+)")?\}(.*?)\{\(btn\)?\}$', line)
    if btn_match:
        cls_attr = f' class="{btn_match.group(1)}"' if btn_match.group(1) else ""
        html_elements.append(f"<button{cls_attr}>{btn_match.group(2)}</button>")
        continue

    title_match = re.match(r'^\{title(?:\s+name="([^"]+)")?\}(.*?)\{\(title\)?\}$', line)
    if title_match:
        cls_attr = f' class="{title_match.group(1)}"' if title_match.group(1) else ""
        html_elements.append(f"<h1{cls_attr}>{title_match.group(2)}</h1>")
        continue

    text_match = re.match(r'^\{text(?:\s+name="([^"]+)")?\}(.*?)\{\(text\)?\}$', line)
    if text_match:
        cls_attr = f' class="{text_match.group(1)}"' if text_match.group(1) else ""
        html_elements.append(f"<p{cls_attr}>{text_match.group(2)}</p>")
        continue

    print(f"VSW Syntax Warning: Unrecognized line -> {line}")

# 6. Build & Open Compiled Output
output_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>VSW-Lang Output</title>
  <style>
    body {{
      background-color: #050714;
      color: white;
      font-family: sans-serif;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
      gap: 16px;
      margin: 0;
    }}
    button {{
      padding: 12px 24px;
      border-radius: 12px;
      border: 2px solid #2563eb;
      background: linear-gradient(to bottom, #000, #00004d);
      color: white;
      font-size: 16px;
      cursor: pointer;
    }}
    {chr(10).join(css_rules)}
    {chr(10).join(css_blocks)}
  </style>
</head>
<body>
  {chr(10).join(html_elements)}
  <script>
    {chr(10).join(js_blocks)}
  </script>
</body>
</html>
"""

out_file = "vsw_output.html"
with open(out_file, "w", encoding="utf-8") as f:
    f.write(output_html)

print(f"Compiled {filename} -> {out_file} successfully!")
webbrowser.open("file://" + os.path.abspath(out_file))
