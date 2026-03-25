import glob
import subprocess
import os
from langchain_core.tools import tool

@tool
def search_codebase_files(pattern: str) -> list[str]:
    """Find files matching a glob pattern.
    
    Args:
        pattern: Glob pattern (e.g., '**/*.py', 'src/**/*.ts')
    
    Returns:
        List of matching file paths, sorted by modification time.
    """
    matches = glob.glob(pattern, recursive=True)
    matches.sort(key=lambda f: os.path.getmtime(f), reverse=True)
    return matches[:20]  # Limit results to avoid context bloat

@tool
def search_code_content(pattern: str, file_glob: str = "**/*") -> list[dict]:
    """Search file contents using grep.
    
    Args:
        pattern: Regex pattern to search for.
        file_glob: Optional glob to limit which files are searched.
    
    Returns:
        List of matches with file path, line number, and content.
    """
    result = subprocess.run(
        ["grep", "-rn", "--include", file_glob, pattern, "."],
        capture_output=True, text=True, timeout=30
    )
    matches = []
    for line in result.stdout.strip().split("\n")[:20]:
        if ":" in line:
            parts = line.split(":", 2)
            matches.append({
                "file": parts[0],
                "line": int(parts[1]),
                "content": parts[2].strip()
            })
    return matches