"""Explicit adapters for retained validators; does not register hooks or execute proposed actions."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('phase', choices=['before-read', 'before-write', 'after-write', 'before-command'])
parser.add_argument('--file')
parser.add_argument('--content-file', help='UTF-8 file containing the proposed complete new content')
parser.add_argument('--command', help='Command to inspect, never executed by this adapter')
parser.add_argument('--offset', type=int)
parser.add_argument('--limit', type=int)
parser.add_argument('--bash', help='Explicit Bash executable; otherwise STUDIO_BASH or Git Bash/PATH')
args = parser.parse_args()
git_bash = Path(os.environ.get('ProgramFiles', r'C:\Program Files')) / 'Git/bin/bash.exe'
bash = args.bash or os.environ.get('STUDIO_BASH') or (str(git_bash) if git_bash.is_file() else shutil.which('bash'))
if not bash:
    parser.error('Bash unavailable: checks NOT ASSESSED. Set STUDIO_BASH.')
payload_input = {}
if args.phase == 'before-command':
    if not args.command:
        parser.error('--command is required')
    payload_input['command'] = args.command
    tool = 'Bash'
    checks = ['validate-commit.sh', 'validate-push.sh']
else:
    if not args.file:
        parser.error('--file is required')
    file_path = (root / args.file).resolve()
    payload_input['file_path'] = file_path.as_posix()
    if args.phase == 'before-read':
        tool = 'Read'
        checks = ['validate-read.sh']
        for key in ('offset', 'limit'):
            if getattr(args, key) is not None:
                payload_input[key] = getattr(args, key)
    else:
        tool = 'Write'
        if args.phase == 'before-write':
            if not args.content_file:
                parser.error('--content-file is required to inspect proposed writes')
            payload_input['content'] = Path(args.content_file).read_text(encoding='utf-8')
            checks = ['validate-registry.sh', 'validate-write.sh']
        else:
            checks = ['validate-assets.sh', 'validate-skill-change.sh']
payload = json.dumps({'tool_name': tool, 'tool_input': payload_input}, ensure_ascii=False)
env = dict(os.environ, STUDIO_PROJECT_ROOT=root.as_posix())
status = 0
for check in checks:
    print('CHECK:', check, flush=True)
    try:
        result = subprocess.run([bash, '.agents/hooks/' + check], input=payload,
                                cwd=str(root), env=env, encoding='utf-8', errors='replace',
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as error:
        print('NOT ASSESSED:', error, file=sys.stderr)
        status = 1
        continue
    print(result.stdout, end='')
    print(result.stderr, end='', file=sys.stderr)
    print('EXIT:', result.returncode, flush=True)
    if result.returncode:
        status = result.returncode if not status else status
sys.exit(status)
