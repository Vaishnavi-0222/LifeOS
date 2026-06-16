#!/usr/bin/env python3
import sys
try:
    import ast
    with open('main.py', 'r', encoding='utf-8') as f:
        ast.parse(f.read())
    print("✅ Syntax OK - main.py is valid Python")
    sys.exit(0)
except SyntaxError as e:
    print(f"❌ Syntax Error: {e}")
    print(f"   Line {e.lineno}: {e.text}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
