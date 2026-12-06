from pathlib import Path
from scripts.validate_task_schema import validate
def test_five_starter_task_layout(): assert validate(Path('tasks'),True)==[]
