# Outline for processing daily ideas into edit queue
# Your full code can expand this

import json
from pathlib import Path

def load_idea(path):
    # Load MD or JSON idea
    return Path(path).read_text()

def prepare_edit_job(idea_text):
    # Parse scenes, montage, songs
    # Return structured dict for your downloader / editor
    return {
        "source": "",
        "main_clips": [],
        "montage_clips": [],
        "songs": {"low": "", "high": ""},
        "caption": "",
        "target_length": 30
    }

if __name__ == "__main__":
    idea = load_idea("ideas/sample_john_wick_ch4.md")
    job = prepare_edit_job(idea)
    print(job)
