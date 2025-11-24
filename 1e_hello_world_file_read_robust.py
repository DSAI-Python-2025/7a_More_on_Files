from pathlib import Path

path = Path("hello_world.txt")

try:
    contents = path.read_text()
except FileNotFoundError:
    print(f"The file {path} does not exist.")
else:
    print(contents)
