"""Confere arquivos da entrega sem instalar dependências."""
from pathlib import Path
import json
import re
import struct
import subprocess

root = Path(__file__).parent
readme = (root / 'README.md').read_text(encoding='utf-8')
delivery = readme.split('## Minha Entrega', 1)[1]
links = re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', readme)
missing = [x for x in links if not x.startswith(('https://', '#')) and x != 'registros/verificacao-tecnica.json' and not (root/x).exists()]
images = {}
for name in ['plano', 'resultado']:
    data = (root / f'evidencias/{name}.png').read_bytes()
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    images[name] = dict(zip(['largura', 'altura'], struct.unpack('>II', data[16:24])))
placeholders = re.findall(r'^_.*_$|Cole aqui', delivery, re.M)
textfiles = [root/'README.md', *list((root/'personalizados').glob('*.md')), *list((root/'registros').glob('*.md'))]
secrets = []
for p in textfiles:
    if re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|-----BEGIN .*PRIVATE KEY-----', p.read_text(encoding='utf-8')):
        secrets.append(str(p.relative_to(root)))
repo = json.loads(subprocess.check_output(['gh', 'repo', 'view', 'EnzoQBragatto/meu-kit-de-ia', '--json', 'isPrivate,url'], text=True))
assert not missing and not placeholders and not secrets and not repo['isPrivate']
report = {'links_locais_ausentes': missing, 'placeholders_na_entrega': placeholders, 'padroes_de_segredos_detectados': secrets, 'imagens_png': images, 'repositorio': repo, 'revisao_visual_dos_prints': 'realizada pelo assistente', 'revisao_humana_final': 'a realizar pelo usuário antes da submissão', 'limite': 'Varredura por padrões não substitui revisão humana.'}
(root/'registros/verificacao-tecnica.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, ensure_ascii=False, indent=2))
