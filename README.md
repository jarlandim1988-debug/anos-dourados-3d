# Anos Dourados 3D

Jogo de mundo aberto em 3D sobre a amizade de Erick, Victor, Silva e Ezio, do maternal à formatura. Tudo em um único arquivo: abra `index.html` no navegador (precisa de internet para carregar o Three.js).

| Tecla | Ação |
|---|---|
| WASD ou setas | Andar |
| Shift | Correr |
| Espaço | Pular |
| E | Interagir (sem nada por perto, gira a câmera) |
| Q / E ou arrastar o mouse | Girar a câmera |
| Tab ou 1 a 4 | Trocar de personagem |
| J / M | Diário / mapa |

No celular, há controle na tela.

São 13 anos escolares com 10 missões cada. O progresso fica salvo no navegador.

## Mudar a história ou os personagens

- Nomes, cor de pele, cabelo, olhos, altura, namoradas e trabalho: `CFG`, em `src/jogo.js`.
- Missões e diálogos: `ANOS`, em `src/missoes.js`.

Depois, junte tudo de novo no `index.html`:

```bash
bash src/build.sh
```

## Personagens no Blender

Corpo, rosto, cabelos, roupas, acessórios e o cachorro Caramelo são esculpidos no Blender 5.3 por scripts em Python, na pasta `blender/`, com esqueleto, pesos, animações e expressões faciais.

`blender/oficina.blend` tem tudo montado, para abrir e explorar no Blender. O jogo não lê esse arquivo: para mudar os bonecos no jogo, altere os scripts e refaça. Precisa de Python 3.13.

```bash
pip install bpy==5.3.1 numpy scipy scikit-image
```

```bash
bash blender/refazer.sh
```

| Script | O que faz |
|---|---|
| `escultura.py` | Ferramentas de escultura |
| `corpo.py`, `rosto.py`, `cabelos.py`, `acessorios.py`, `cachorro.py` | Formas de cada peça |
| `pecas.py`, `elenco.py` | Geram e reúnem as peças |
| `esqueleto.py`, `animar.py` | Ossos, pesos, poses e animações |
| `montar.py` | Sombreamento, versões leves e o pacote `src/modelos.js` |
