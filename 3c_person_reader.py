from pathlib import Path
import json

path = Path('person.json')
contents = path.read_text()
person = json.loads(contents)

print(person)
