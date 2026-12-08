"""Validate native skill metadata, references and absence of active Claude bootstrap syntax."""
import re
from pathlib import Path
import sys

try:
    import yaml
except ImportError:
    sys.exit('NOT ASSESSED: PyYAML required for this validator (python -m pip install PyYAML)')

root = Path(__file__).resolve().parents[1]
errors = []
skills = sorted((root / '.agents/skills').glob('*/SKILL.md'))
roles = sorted((root / '.agents/agents').glob('*.md'))
for path in skills + roles:
    text = path.read_text(encoding='utf-8')
    try:
        assert text.startswith('---\n')
        header = yaml.safe_load(text.split('---', 2)[1])
        assert isinstance(header, dict)
        expected = path.parent.name if path.name == 'SKILL.md' else path.stem
        assert header.get('name') == expected
        assert isinstance(header.get('description'), str) and header['description'].strip()
        assert set(header) <= {'name', 'description', 'license', 'metadata', 'compatibility'}
    except (AssertionError, IndexError, yaml.YAMLError) as error:
        errors.append(str(path.relative_to(root)) + ': invalid metadata ' + str(error))
    if '.agents/docs/codex-runtime.md' not in text:
        errors.append(str(path.relative_to(root)) + ': missing runtime contract')
for folder in ['skills', 'agents', 'docs']:
    for path in (root / '.agents' / folder).rglob('*.md'):
        text = path.read_text(encoding='utf-8')
        if re.search(r'(?m)^!`|CLAUDE_SKILL_DIR|CLAUDE_CODE_|\bAskUserQuestion\b|\bsubagent_type\s*:', text):
            errors.append(str(path.relative_to(root)) + ': active vendor-only syntax')
        # Literal resource references only; dynamic/templates and examples are inspected by workflow reviews.
        for ref in re.findall(r'`((?:\.agents/)[^`\s]+)`', text):
            if any(ch in ref for ch in '*[]<>|$') or ref.endswith(('/', '...', '…')):
                continue
            if not (root / ref).exists():
                errors.append(str(path.relative_to(root)) + ': missing resource ' + ref)
for path in (root / '.agents/skills').glob('*/agents/openai.yaml'):
    try:
        header = yaml.safe_load(path.read_text(encoding='utf-8'))
        assert isinstance(header['policy']['allow_implicit_invocation'], bool)
    except (AssertionError, KeyError, TypeError, yaml.YAMLError):
        errors.append(str(path.relative_to(root)) + ': invalid invocation policy')
print('Skills:', len(skills), 'Roles:', len(roles))
for error in sorted(set(errors)):
    print('FAIL:', error)
print('PASS' if not errors else 'FAIL', 'native metadata and literal-resource checks')
sys.exit(bool(errors))
