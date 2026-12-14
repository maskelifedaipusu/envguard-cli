import argparse
import os
import re
import sys

SECRET_PATTERNS = {
    "OpenAI API Key": r"sk-[a-zA-Z0-9]{20,}",
    "GitHub Token": r"ghp_[a-zA-Z0-9]{36}",
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "Generic Secret": r"(?i)(api_key|secret_key|password|token)\s*=\s*['\"][^'\"]{8,}['\"]"
}

def parse_env_keys(filepath):
    keys = set()
    if not os.path.exists(filepath):
        return keys
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key = line.split("=", 1)[0].strip()
                keys.add(key)
    return keys

def check_env_sync(env_path=".env", example_path=".env.example"):
    if not os.path.exists(example_path):
        print(f"⚠️  {example_path} tapılmadı.")
        return True
    if not os.path.exists(env_path):
        print(f"❌ {env_path} tapılmadı! {example_path} əsasında yaradın.")
        return False

    env_keys = parse_env_keys(env_path)
    example_keys = parse_env_keys(example_path)
    missing = example_keys - env_keys

    if missing:
        print(f"❌ {env_path} faylında çatışmayan açarlar: {', '.join(sorted(missing))}")
        return False
    print("✅ Bütün .env dəyişənləri qaydasındadır.")
    return True

def scan_secrets(directory="."):
    issues_found = False
    ignore_dirs = {".git", "venv", ".venv", "node_modules", "__pycache__"}

    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        for file in files:
            if file.startswith(".env") or file.endswith((".png", ".jpg", ".pyc")):
                continue
            filepath = os.path.join(root, file)
            try:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    for line_num, line in enumerate(f, 1):
                        for name, pattern in SECRET_PATTERNS.items():
                            if re.search(pattern, line):
                                print(f"🚨 [{name}] aşkarlandı -> {filepath}:{line_num}")
                                issues_found = True
            except Exception:
                continue

    if not issues_found:
        print("✅ Kod bazasında gizli açar (secret leak) tapılmadı.")
    return not issues_found

def main():
    parser = argparse.ArgumentParser(description="EnvGuard: .env yoxlayıcı və secret skaner")
    parser.add_argument("command", choices=["check", "scan", "all"], help="İcra ediləcək əmr")
    args = parser.parse_args()

    ok = True
    if args.command in ("check", "all"):
        ok = check_env_sync() and ok
    if args.command in ("scan", "all"):
        ok = scan_secrets() and ok

    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
