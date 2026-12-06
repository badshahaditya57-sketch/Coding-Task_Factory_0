import logging
from datetime import datetime,timezone
from pathlib import Path
def create_run_dir():
 p=Path('runs')/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'); p.mkdir(parents=True,exist_ok=False); return p
def get_logger(p):
 l=logging.getLogger('task_factory.'+p.name); l.setLevel(logging.INFO); l.handlers.clear(); f=logging.Formatter('%(asctime)s %(levelname)s %(message)s')
 for h in (logging.FileHandler(p/'pipeline.log'),logging.StreamHandler()): h.setFormatter(f); l.addHandler(h)
 return l
