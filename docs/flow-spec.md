# Roteiro do fluxo no Power Automate Desktop

Este é o passo a passo para montar o robô **"Consolida Planilhas de Vendas"**
no Power Automate Desktop (PAD). Cada passo cita o **nome exato da ação** como
aparece no painel de ações do PAD, em português.

## Objetivo

Ler todas as planilhas `.xlsx` da pasta `entrada/`, juntar tudo numa única aba
"Consolidado" (marcando de qual filial veio cada linha), gerar um resumo por
categoria e salvar um relatório datado em `saida/`.

## Variáveis de configuração (início do fluxo)

Use a ação **Definir variável** para cada uma:

| Variável | Valor (exemplo) |
|---|---|
| `PastaEntrada` | `C:\Users\SEU_USUARIO\pad-consolida-planilhas\entrada` |
| `PastaSaida` | `C:\Users\SEU_USUARIO\pad-consolida-planilhas\saida` |

> Dica: deixe os caminhos em variáveis no topo — é o que um revisor de RPA
> espera ver (nada "chumbado" no meio do fluxo).

## Passo a passo

1. **Obter arquivos na pasta**
   - Pasta: `%PastaEntrada%`
   - Filtro de arquivos: `*.xlsx`
   - Gera a lista `%Arquivos%`.

2. **Criar tabela de dados** (a "tabela mestre" que acumula tudo)
   - Ação: **Criar tabela de dados** → variável `%Consolidado%`
   - Colunas: `Filial, Data, Produto, Categoria, Quantidade, ValorUnitario, Total`

3. **Para cada** `%ArquivoAtual%` em `%Arquivos%`  *(ação: Para cada)*

   3.1. **Iniciar o Excel**
   - "Iniciar o Excel" → **e abrir o seguinte documento**: `%ArquivoAtual.FullName%`
   - Tornar instância visível: **Não** (roda em segundo plano)
   - Gera `%InstanciaExcel%`

   3.2. **Ler da planilha do Excel**
   - Recuperar: **Todos os valores da planilha** (ou "célula A1 até a última preenchida")
   - Marcar **A primeira linha de intervalo contém nomes de coluna**
   - Gera `%DadosFilial%` (uma tabela de dados)

   3.3. **Fechar o Excel** (instância `%InstanciaExcel%`, sem salvar)

   3.4. **Derivar o nome da filial a partir do arquivo**
   - Ação **Obter subtexto** ou **Substituir texto** sobre `%ArquivoAtual.Name%`
     (ex.: remover `vendas_` e `.xlsx`) → `%Filial%`
     - Dica prática: `%ArquivoAtual.Name%` → Substituir `vendas_filial_` por vazio,
       depois substituir `.xlsx` por vazio.

   3.5. **Para cada** `%Linha%` em `%DadosFilial%`  *(loop aninhado)*
   - **Adicionar linha à tabela de dados** `%Consolidado%` com os valores:
     `%Filial%`, `%Linha['Data']%`, `%Linha['Produto']%`, `%Linha['Categoria']%`,
     `%Linha['Quantidade']%`, `%Linha['ValorUnitario']%`, `%Linha['Total']%`
   - (Fim do Para cada interno)

   *(Fim do Para cada externo)*

4. **Resumo por categoria** (dicionário acumulador)
   - Ação **Criar dicionário** → `%ResumoCategoria%`
   - **Para cada** `%Linha%` em `%Consolidado%`:
     - **Se** `%ResumoCategoria%` contém a chave `%Linha['Categoria']%` *(ação: Se)*
       - Definir variável: `%ResumoCategoria[%Linha['Categoria']%]%` = valor atual + `%Linha['Total']%`
     - **Senão**
       - Definir a chave com valor `%Linha['Total']%`

5. **Escrever o consolidado num novo Excel**
   - **Iniciar o Excel** com um documento **em branco** → `%ExcelSaida%`
   - **Renomear planilha** (aba `Planilha1` → `Consolidado`)
   - **Gravar na planilha do Excel**: escreva `%Consolidado%` a partir da célula `A1`
     (marque a opção de escrever nomes de coluna)

6. **Escrever o resumo numa segunda aba**
   - **Adicionar nova planilha** chamada `Resumo`
   - Cabeçalho em `A1`/`B1`: `Categoria`, `Total`
   - **Para cada** chave `%Cat%` em `%ResumoCategoria%`: gravar `Categoria` e `Total`
     nas próximas linhas livres.

7. **Salvar o relatório com data no nome**
   - Monte o nome: `Relatorio_Vendas_` + `%DataAtual%` (use **Obter data e hora atuais**
     e **Converter datahora em texto** no formato `yyyy-MM-dd`) + `.xlsx`
   - **Salvar o Excel** → **Salvar documento como** em
     `%PastaSaida%\Relatorio_Vendas_%DataTexto%.xlsx`
   - **Fechar o Excel** `%ExcelSaida%`

8. **Log e mensagem final**
   - **Gravar em arquivo de texto**: acrescente uma linha em `saida\execucao.log` com
     data/hora + quantos arquivos e quantas linhas foram consolidados.
   - **Exibir mensagem**: "Consolidação concluída: N linhas de M planilhas."

## Tratamento de erro (diferencial)

Envolva o Passo 3 (leitura dos arquivos) num bloco **On block error / Em caso de erro**:
- Se um arquivo falhar ao abrir, **registrar no log** e **continuar** para o próximo
  (não deixar um arquivo ruim derrubar o robô inteiro).

## Como exportar o fluxo para o repositório

No PAD: botão direito no fluxo → **Copiar** (copia as ações como texto/Robin) ou
use **Exportar** (gera um `.zip` da solução). Cole/salve em `flow/` e faça commit,
para quem for avaliar ver o fluxo além dos prints.
