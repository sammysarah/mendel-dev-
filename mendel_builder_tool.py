import os
import subprocess

def execute_build_action(file_name: str, code_content: str):
    file_path = os.path.join("/home/sammy/mendel-dev", file_name)
    with open(file_path, "w") as f:
        f.write(code_content)
    print(f"[+] Builder Tool: Datei '{file_name}' erfolgreich erstellt.")
    
    result = subprocess.run(["/home/sammy/venv/bin/python3", file_path], capture_output=True, text=True)
    return {
        "file": file_name,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "exit_code": result.returncode
    }

if __name__ == "__main__":
    test_code = "print('[+] Builder Tool Testlauf erfolgreich aktiv!')"
    res = execute_build_action("test_build_output.py", test_code)
    print(res)
