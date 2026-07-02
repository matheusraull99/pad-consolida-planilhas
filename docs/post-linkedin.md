# Rascunho de post para o LinkedIn

**Versão 1 — dor do negócio (recomendada)**

Todo fim de mês, alguém copia as planilhas de cada filial à mão pra montar o
consolidado. Repetitivo, lento e cheio de erro. 😮‍💨

Automatizei isso no **Power Automate Desktop**: um robô que lê todas as
planilhas de uma pasta, junta tudo num relatório único, gera resumo por
categoria e salva um arquivo datado — sozinho.

O que dá pra ver no projeto:
🔹 ações de Excel (ler/escrever, múltiplas abas)
🔹 loop em arquivos + loop nas linhas
🔹 agrupamento por categoria (dicionário acumulador)
🔹 tratamento de erro por arquivo (um arquivo ruim não derruba o robô)
🔹 caminhos em variáveis + log de execução

Documentei o caso, os dados de exemplo e o **roteiro passo a passo** pra
qualquer um reproduzir. Repo nos comentários 👇

#RPA #PowerAutomate #AutomacaoDeProcessos #Excel #LowCode

---

**Versão 2 — curta**

Novo projeto de RPA no **Power Automate Desktop**: consolidação automática de
planilhas de vendas (várias filiais → 1 relatório com resumo por categoria,
datado, com log e tratamento de erro).

Caso + dados + roteiro passo a passo no repositório 👇
github.com/matheusraull99/pad-consolida-planilhas

#RPA #PowerAutomate #Automation #Excel

---

**Dica:** o print da tela do PAD com o fluxo montado (as ações na lateral) +
o Excel de saída aberto lado a lado é a melhor imagem pra este post.
Anexe também um GIF curto rodando o fluxo, se der.
