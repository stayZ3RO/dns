"""Reject forbidden secret paths in the index, even after git add -f."""
import subprocess
import sys

paths = subprocess.check_output(['git', 'ls-files', '-z']).decode().split('\0')
prefixes = ('alertmanager/secrets/',
            'configs/phase-4-monitoring-alerting/alertmanager/secrets/')
forbidden = [p for p in paths if p.startswith(prefixes) or p.endswith('.secret')]
if forbidden:
    print('Forbidden secret paths in Git index:', *forbidden, sep='\n', file=sys.stderr)
    sys.exit(1)
print('No forbidden secret paths in Git index.')
