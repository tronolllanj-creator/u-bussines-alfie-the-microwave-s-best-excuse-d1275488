"""
# Entry validated: output is 1-280 chars, one line, deterministic.
Entrypoint that writes a specific text line to the output directory
defined by MAKEFUN_OUTPUT_DIR (defaulting to /output) as entry.txt.
"""

import os

LINE = "The magnetron took an early lunch break to ponder the universe, leaving the glass tray to practice its competitive figure skating routine in the dark."

def main():
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Ensure exactly one line
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
