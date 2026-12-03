import os

LINE = "I delivered three minutes of flawless spinning and zero warmth because spinning is how I participate."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")
    
    content = LINE + "\n"
    
    if len(content) < 1 or len(content) > 280:
        raise ValueError(f"Content length {len(content)} not in range 1-280")
    
    lines = content.splitlines()
    if len(lines) != 1:
        raise ValueError(f"Content has {len(lines)} lines, expected exactly 1")
    
    if not content.strip():
        raise ValueError("Content is blank or only whitespace")
    
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"Entry written: {entry_path} ({len(content)} bytes)")

if __name__ == "__main__":
    main()