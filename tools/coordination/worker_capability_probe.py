"""Passive Kilo CLI preflight. Never invokes a model or reads credential stores."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys


def probe(executable=None):
    binary = executable or shutil.which('kilo') or shutil.which('kilocode')
    result = {'worker': 'kilo', 'state': 'CLI_NOT_FOUND_ON_THIS_HOST',
              'ai_invoked': False, 'credentials_inspected': False,
              'deepai': 'REQUIRES_SUPPORTED_HOST_INTERFACE_VERIFICATION',
              'supported_commands_in_help': []}
    if not binary:
        return result
    binary = str(Path(binary).resolve())
    if not Path(binary).is_file():
        result.update(state='CONFIGURED_EXECUTABLE_MISSING')
        return result
    try:
        version = subprocess.run([binary, '--version'], capture_output=True, text=True, timeout=20)
        help_result = subprocess.run([binary, '--help'], capture_output=True, text=True, timeout=20)
        result.update(version_exit=version.returncode, help_exit=help_result.returncode)
        if version.returncode or help_result.returncode:
            result['state'] = 'CLI_PREFLIGHT_FAILED_NO_INVOCATION'
            return result
        # Do not publish arbitrary local diagnostic output or environment/config values.
        found_version = re.search(r'\b\d+\.\d+\.\d+(?:[-+][A-Za-z0-9.-]+)?\b', version.stdout)
        result['version'] = found_version.group(0) if found_version else 'UNPARSED'
        result['supported_commands_in_help'] = [c for c in ('run', 'serve', 'attach', 'acp', 'session')
                                                if re.search(r'\b' + c + r'\b', help_result.stdout)]
        result['state'] = 'CLI_PRESENT_MODEL_ROUTE_NOT_TESTED'
    except (OSError, subprocess.TimeoutExpired) as exc:
        result.update(state='CLI_PREFLIGHT_ERROR', error=type(exc).__name__)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kilo-executable', help='Exact operator-approved executable, not a command string')
    parser.add_argument('--output', help='Private JSON report path')
    args = parser.parse_args()
    result = probe(args.kilo_executable)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
