# Automatizar

Onde eu brinco de fazer o computador trabalhar sozinho.

## Robô de consulta de ordem de compra

[`Projetos/AcessoSO.py`](./Projetos/AcessoSO.py)

Consultar uma ordem de compra no ERP era sempre o mesmo caminho: abrir, logar, entrar em Ordens de Compra e pesquisar. Então fiz um robô com `pyautogui` que faz isso por mim.

A senha é digitada com `getpass`, então não aparece na tela. As posições dos cliques ficam todas num lugar só, e tem um modo `calibrar` pra descobrir as coordenadas no seu monitor. Se der algo errado, é só jogar o mouse no canto de cima da tela que ele para.

```bash
pip install pyautogui
python Projetos/AcessoSO.py            # faz a consulta
python Projetos/AcessoSO.py calibrar   # mostra onde o mouse está
```

## Análise de produto com árvore de decisão

[`Projetos/AnalisedeProduto.py`](./Projetos/AnalisedeProduto.py)

Meu primeiro contato com machine learning. O script tenta prever se um produto vai ter boa saída olhando as vendas do mês, a variação de preço e quanto tempo ele está parado no estoque. Os dados são inventados pelo próprio script, é só pra estudo.

No final ele mostra a acurácia, o que mais pesou na decisão e salva o desenho da árvore em `arvore_decisao.png`.

```bash
pip install scikit-learn pandas matplotlib
python Projetos/AnalisedeProduto.py
```

## Aulas

Na pasta `Aulas/` estão os primeiros testes com `pyautogui`: abrir programa, digitar e clicar.
