import sys
from pathlib import Path
sys.argv = [sys.argv[0]] + sys.argv[1:]
exec(open(Path(__file__).with_name("render.py")).read().split('sys.argv = ["render_report.py"]')[0])
report, contexts, observations, relations = render_report.read_report(Path(sys.argv[2]))
graph = render_report.load()
render_report.validate(report, contexts, observations, relations, graph)
for o in observations:
    print(o["observation"], o["location"], o["_scope"])
