import subprocess
import re
import os

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Run ESLint and capture output
def run_eslint():
    print("Running ESLint to capture errors...")
    result = subprocess.run([
        "npx", "eslint", ".", "--ext", ".js,.jsx,.ts,.tsx"
    ], capture_output=True, text=True, cwd=PROJECT_DIR)
    return result.stdout + result.stderr

# 2. Run ESLint with --fix for auto-fixable issues
def run_eslint_fix():
    print("Running ESLint with --fix...")
    subprocess.run([
        "npx", "eslint", ".", "--ext", ".js,.jsx,.ts,.tsx", "--fix"
    ], cwd=PROJECT_DIR)

# 3. Parse ESLint output for actionable errors
def parse_eslint_output(output):
    react_errors = []
    unused_var_errors = []
    any_type_errors = []
    for line in output.splitlines():
        if 'React' in line and 'must be in scope when using JSX' in line:
            react_errors.append(line)
        if 'is defined but never used' in line:
            unused_var_errors.append(line)
        if 'Unexpected any' in line:
            any_type_errors.append(line)
    return react_errors, unused_var_errors, any_type_errors

# 4. Attempt to fix missing React imports (safe fix)
def fix_react_imports():
    print("Attempting to add missing 'import React from \'react\'' to files...")
    for root, _, files in os.walk(PROJECT_DIR):
        for file in files:
            if file.endswith('.tsx') or file.endswith('.jsx'):
                file_path = os.path.join(root, file)
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                if '<' in content and 'import React' not in content:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write("import React from 'react';\n" + content)
                    print(f"Added React import to {file_path}")

# 5. Print summary
def print_summary(react_errors, unused_var_errors, any_type_errors):
    print("\n--- Linter Error Summary ---")
    print(f"Missing React imports: {len(react_errors)}")
    print(f"Unused variables/imports: {len(unused_var_errors)}")
    print(f"'any' type usage: {len(any_type_errors)}")
    print("Other errors may remain. Please review manually for complex issues.")

if __name__ == "__main__":
    output = run_eslint()
    run_eslint_fix()
    fix_react_imports()
    output = run_eslint()  # Re-run to get updated errors
    react_errors, unused_var_errors, any_type_errors = parse_eslint_output(output)
    print_summary(react_errors, unused_var_errors, any_type_errors)
    print("\nAI Linter Fixer complete. Please review your code and run tests!") 