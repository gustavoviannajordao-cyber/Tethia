// Redesenha assets/vistas/ a partir de cenas.js. Só é preciso quando um desenho muda.
// Uso: node ferramentas/vistas.js (precisa do Playwright e do Pillow)
const Cena = require('../pesquisa/propostas/vistas/cenas.js'), { chromium } = require('playwright');
const { execFileSync } = require('child_process'), path = require('path'), fs = require('fs'), os = require('os');
(async () => {
  const saida = path.join(__dirname, '../assets/vistas'), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vistas-'));
  const b = await chromium.launch();
  const fila = [...Cena.nomes];
  await Promise.all([1, 2, 3, 4].map(async () => {
    const p = await b.newPage({ viewport: { width: 1200, height: 1000 }, deviceScaleFactor: 1.5 });
    while (fila.length) {
      const n = fila.pop();
      await p.setContent(`<style>body{margin:0}svg{width:1200px;height:1000px;display:block}${Cena.css}</style>${Cena.svg(n)}`);
      await p.screenshot({ path: path.join(tmp, n + '.png') });
    }
  }));
  await b.close();
  execFileSync('python3', ['-c', `
import sys,glob,os
from PIL import Image
for a in glob.glob(sys.argv[1]+'/*.png'):
    i=Image.open(a).convert('RGB'); n=os.path.basename(a)[:-4]
    i.save(f'{sys.argv[2]}/{n}.webp',quality=72,method=6)
    i.resize((480,400),Image.LANCZOS).save(f'{sys.argv[2]}/{n}-p.webp',quality=74,method=6)`, tmp, saida]);
  fs.rmSync(tmp, { recursive: true });
})();
