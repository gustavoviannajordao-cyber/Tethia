"""Monta os três rascunhos: python3 montar.py [saida.html]. Dados, vistas e símbolos vêm da proposta Vistas."""
import sys, re, json, runpy
from pathlib import Path
AQUI = Path(__file__).resolve().parent; V = AQUI.parent/'vistas'
saida = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI/'prototipo.html'
sys.argv = ['montar.py', '/dev/null']; D = runpy.run_path(str(V/'montar.py'))['D']
b = (V/'base.html').read_text(encoding='utf8')
comum = '\n'.join(re.search(r'^const ' + n + r'=.*$', b, re.M)[0] for n in ('LEG', 'PT', 'SIM', 'SEC', 'CRON'))
t = (AQUI/'base.html').read_text(encoding='utf8')
t = t.replace('/*DADOS*/', json.dumps(D, ensure_ascii=False).replace('</', '<\\/')).replace('/*COMUM*/', comum)
t = t.replace('/*CENAS*/', (V/'cenas.js').read_text(encoding='utf8').replace("if(typeof module!=='undefined')module.exports=Cena;", ''))
saida.write_text(t, encoding='utf8'); print(len(D), 'textos', len(t)//1024, 'KB')
