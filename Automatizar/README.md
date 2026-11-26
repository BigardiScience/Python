# Automatizar

Estudos de automação e IA com Python.

## Projetos

### Robô de consulta de Ordem de Compra (`Projetos/AcessoSO.py`)
Automação de tela (RPA) com **pyautogui**: o robô abre o ERP, faz login, entra em Ordens de Compra e
pesquisa a SO informada, sem ninguém tocar no mouse.

- senha digitada com `getpass` (não aparece na tela);
- posições dos cliques num só lugar (`POSICOES`) e modo `calibrar` para ajustá-las;
- parada de emergência: mouse no canto superior esquerdo da tela.

```bash
pip install pyautogui
python Projetos/AcessoSO.py            # consulta
python Projetos/AcessoSO.py calibrar   # mostra a posição do mouse
```

### Análise de produto com Árvore de Decisão (`Projetos/AnalisedeProduto.py`)
Machine learning com **scikit-learn**: prevê se um produto terá boa saída a partir de vendas no mês,
variação de preço e semanas em estoque. Os dados são simulados pelo próprio script, para estudo.
Mostra a acurácia, o peso de cada informação e salva o desenho da árvore em `arvore_decisao.png`.

```bash
pip install scikit-learn pandas matplotlib
python Projetos/AnalisedeProduto.py
```

## Aulas
`Aulas/` traz os primeiros exercícios com pyautogui (abrir programas, digitar, clicar).
