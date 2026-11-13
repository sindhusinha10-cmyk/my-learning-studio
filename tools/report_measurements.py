#!/usr/bin/env python3
"""The four measurements every report carries from wave 1 P47 onward.

The order is one line long and it is the reason this file exists: every report
prints four rows, and those four rows are the four commands below, run on the
tree the report is about, with their exit codes taken from the process and not
from a pipe.

    python3 tools/station_words.py            the words a station takes
    python3 tools/build_book.py --check       the book surface
    python3 tools/build_polity.py --check     the site surface
    python3 tools/coverage_audit.py --gaps    the 36 gap rows, four states

A number in a report that was not produced by one of these four, on this tree,
at the commit the report names, is not a number this repository can stand
behind. So the tool runs each command with its standard output captured and its
standard error captured, prints the command, the exit code, and the last line
the command said, and then prints one overall exit code: 0 only when all four
are 0.

    python3 tools/report_measurements.py ; echo "EXIT=$?"

What it does not do: it does not run the four in a pipe, so a broken pipe cannot
be mistaken for a gate result, and it does not print a stale number if a command
fails. A failed command prints its exit code and the last line it managed to
say, and the overall exit is 1, which is the report's cue to say so.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

MEASURED = (
    ('station_words.py', '', 'the words a station takes, and the words a page takes'),
    ('build_book.py', '--check', 'the book surface'),
    ('build_polity.py', '--check', 'the site surface'),
    ('coverage_audit.py', '--gaps', 'the 36 gap rows, four states'),
)


def run(script, argument=''):
    """(exit code, last non empty line). Stderr is folded into the same read."""
    command = [sys.executable, os.path.join(HERE, script)]
    if argument:
        command.append(argument)
    done = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT)
    text = done.stdout.decode('utf-8', 'replace')
    said = [line.strip() for line in text.splitlines() if line.strip()]
    return done.returncode, (said[-1] if said else 'said nothing')


def main(argv):
    only = [a for a in argv[1:] if not a.startswith('-')]
    worst = 0
    print('MEASURED FOUR, on the tree at %s, in the report shape of section 10'
          % ROOT)
    for number, (script, argument, note) in enumerate(MEASURED, 1):
        if only and script not in only:
            continue
        code, said = run(script, argument)
        worst = worst or code
        print('  row %d  python3 tools/%s %-8s exit %d   %s'
              % (number, script, argument, code, note))
        print('         says  %s' % said[:150])
    print('MEASURED FOUR: overall exit %d, %s'
          % (worst, 'all four agree the tree is green'
             if worst == 0 else 'a command above failed, and the report says so'))
    return worst


if __name__ == '__main__':
    sys.exit(main(sys.argv))
