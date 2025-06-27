import os
import sys
import requests
import py_compile

# Get Claude API key from argument or environment variable
def get_api_key():
    if len(sys.argv) > 1:
        return sys.argv[1]
    api_key = os.environ.get('CLAUDE_API_KEY')
    if not api_key:
        print("Claude API key must be provided as an argument or in the CLAUDE_API_KEY environment variable.")
        sys.exit(1)
    return api_key

def check_python_file(filepath):
    try:
        py_compile.compile(filepath, doraise=True)
        return None  # No error
    except py_compile.PyCompileError as e:
        return str(e)
    except Exception as e:
        # Not a Python file or other error
        return None

def fix_with_claude(code, error, api_key):
    url = "https://api.anthropic.com/v1/messages"
    headers = {
        "x-api-key": api_key,
        "content-type": "application/json"
    }
    prompt = (
        "You are an expert Python developer. "
        "Here is a file with Python code and an error. "
        f"Error: {error}\n"
        "Please fix the error and return the corrected code only."
    )
    data = {
        "model": "claude-3-opus-20240229",
        "max_tokens": 2048,
        "messages": [
            {"role": "user", "content": prompt + "\n\n" + code}
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        result = response.json()
        return result['content'][0]['text'] if 'content' in result and result['content'] else None
    else:
        print(f"Claude API error: {response.status_code} {response.text}")
        return None

def scan_and_fix_all_files(api_key):
    files_checked = 0
    errors_found = 0
    fixes_applied = 0
    for root, _, files in os.walk(os.getcwd()):
        for file in files:
            filepath = os.path.join(root, file)
            # Try to read and check as Python code
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    code = f.read()
                # Write code to a temp file for compilation
                import tempfile
                with tempfile.NamedTemporaryFile('w', delete=False, suffix='.py', encoding='utf-8') as tmpf:
                    tmpf.write(code)
                    tmp_path = tmpf.name
                error = check_python_file(tmp_path)
                os.unlink(tmp_path)
                files_checked += 1
                if error:
                    errors_found += 1
                    print(f"Error in {filepath}: {error}")
                    fixed_code = fix_with_claude(code, error, api_key)
                    if fixed_code:
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(fixed_code)
                        fixes_applied += 1
                        print(f"Fixed {filepath}")
                    else:
                        print(f"Could not fix {filepath}")
            except Exception:
                # Not a text file or not readable as Python code
                continue
    print("\n--- Report ---")
    print(f"Files checked: {files_checked}")
    print(f"Errors found: {errors_found}")
    print(f"Fixes applied: {fixes_applied}")

def main():
    api_key = get_api_key()
    scan_and_fix_all_files(api_key)

if __name__ == "__main__":
    main() 