"""Monta o protótipo: python3 montar.py [saida.html]. Usa os textos de conteudo/."""
import sys, re, json
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent)); from dados import D, P, s
t = (AQUI/'base.html').read_text(encoding='utf8')
def lk(m):
    assert m[1] in P, m[1]; return f'<a href="#{s(m[1])}">{m[2] or m[1]}</a>'
t = re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', lk, t)
t = t.replace('/*DADOS*/', json.dumps(D, ensure_ascii=False).replace('</', '<\\/'))
t = re.sub(r'(<div class="antes">\s*<h2.*?</h2>)', r'\1<span class="oc">Antes do pacto:</span>', t, flags=re.S)
t = re.sub(r'<div class="depois( vago)?">', r'<div class="depois\1"><span class="oc">Depois do pacto:</span>', t)
Path(sys.argv[1] if len(sys.argv) > 1 else AQUI/'prototipo.html').write_text(t, encoding='utf8'); print(len(D), 'textos', len(t)//1024, 'KB')
