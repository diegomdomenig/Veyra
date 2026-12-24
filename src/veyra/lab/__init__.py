"""The alpha lab: many agents send alpha ideas, one service on this PC tests them in seconds.

- ``store``: the SQLite database everything goes through (queue, ideas, tests, notes, search);
- ``guard``: what an idea file may do: static scan, private module, fence around its code;
- ``worker``: a process with the warmed evaluation engine, one job at a time;
- ``service``: the supervisor: time limits, memory, replacement of dead workers;
- ``answer``: a result as numbers, as short text and as a verdict;
- ``client``: the command line (``veyra lab ...``), which only talks to the database.

Design: docs/lab/design.md. For agents who send ideas: docs/lab/README.md. Nothing is imported
here, so that a client starts fast.
"""
