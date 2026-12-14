# Run a scratch script with run logging disabled (for debugging on partial data).
import runpy, sys
from veyra.research.intraday import events as E
E.log_run = lambda *a, **k: None
sys.argv = sys.argv[1:] + ["_dry"]
runpy.run_path(sys.argv[0], run_name="__main__")
