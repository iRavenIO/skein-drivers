"""The smallest agent: it reads the task and writes its result."""

import json
import sys

asked = json.load(sys.stdin)
words = len(asked["task"].split())
json.dump({"result": {"verdict": "good", "notes": words}, "cost": 2.0, "unit": "words"}, sys.stdout)
