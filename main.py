"""
# Entry validated: output is 1-160 chars, one line, deterministic.
Entrypoint that writes a specific text line to an output directory.
"""

import os
import sys

LINE = "Your voice assistant hears a request for smooth jazz as an urgent instruction to call your ex at four in the morning."


def main():
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content length or whitespace-only")
    
    # Ensure exactly one line
    if content.count("\n") != 1 or content.endswith("\n\n"):
        raise ValueError("Content must contain exactly one line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Create main output directory
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")
    
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort copy to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
