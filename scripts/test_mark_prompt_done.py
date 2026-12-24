import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class PromptTrackerTest(unittest.TestCase):
    def test_recommendations_survive_status_updates(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            (work / 'scripts').mkdir()
            (work / 'tracker').mkdir()
            script = work / 'scripts/mark_prompt_done.py'
            script.write_bytes((root / 'scripts/mark_prompt_done.py').read_bytes())
            tracker = work / 'tracker/prompt-tracker.json'
            prompts = json.loads((root / 'tracker/prompt-tracker.json').read_text())['prompts']
            batch = [p for p in prompts if 76 <= p['id'] <= 110]
            self.assertEqual([p['id'] for p in batch], list(range(76, 111)))
            for prompt in batch:
                prompt['status'] = 'pending'
            tracker.write_text(json.dumps({'project': 'test', 'prompts': batch}))
            subprocess.run([sys.executable, script, '76'], check=True, capture_output=True)
            updated = json.loads(tracker.read_text())
            self.assertEqual(updated['next_prompt'], 77)
            rendered = (work / 'tracker/PROMPT_TRACKER.md').read_text()
            for prompt in updated['prompts']:
                level = prompt['reasoning_level']
                source = (root / prompt['file']).read_text()
                self.assertIn(f'**Recommended reasoning level:** `{level}`', source)
                self.assertIn(f"(../{prompt['file']}) | `{level}` |", rendered)
