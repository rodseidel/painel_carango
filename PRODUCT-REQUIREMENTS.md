# Requisitos do Produto — Painel Carango

## 1. Objetivo

Oferecer uma ferramenta interativa e autocontida que, a partir de exportações `.xls` do [app Carango](https://play.google.com/store/apps/details?id=br.com.carango&hl=pt_BR), responda de forma clara e visual: **qual combustível é mais vantajoso para o veículo?**

---

## 2. Público-Alvo

Usuários do app Carango (ou qualquer pessoa com planilha de abastecimentos no layout especificado) que desejam analisar custo-benefício de combustíveis, simular gastos e acompanhar evolução de consumo.

---

## 3. Plataforma de Publicação

| Requisito | Detalhe |
|-----------|---------|
| **Destino** | Google Sites — incorporação via iframe |
| **Arquitetura** | Arquivos HTML 100% autocontidos (CSS, JS, SVG, parser XLS embutidos) |
| **Dependências externas** | Nenhuma (sem CDN, sem frameworks, sem backend) |
| **Compatibilidade** | Sandbox de iframe do Google Sites, `localStorage` protegido por `try/catch` |

---

## 4. Páginas

### 4.1 Página Início (`index.html`)

| ID | Requisito |
|----|-----------|
| I-01 | Apresentar de forma sucinta os 6 recursos principais do painel em cards visuais |
| I-02 | Dar crédito ao app Carango com link para a Play Store |
| I-03 | Seção expansível **Metodologia, Regras e Detalhamento dos Cálculos** com rolagem automática ao abrir |
| I-04 | Dentro da Metodologia: especificação do layout `.xls` (colunas, formatos, regras) |
| I-05 | Botão **Baixar Template .xls** que gera arquivo BIFF8/OLE2 válido (com registro `DIMENSIONS`) diretamente no navegador |

### 4.2 Página Painel Consumo (`painel_consumo.html`)

| ID | Requisito |
|----|-----------|
| P-01 | Carregar dados iniciais embutidos no HTML para funcionar sem importação |
| P-02 | Importar novos arquivos `.xls` (BIFF8/OLE2) e `.csv` diretamente no navegador |
| P-03 | Parser BIFF8/OLE2 completo (`parseXLS`) para leitura de exportações do Carango |
| P-04 | Processamento 100% local — nenhum dado enviado a servidores externos |

---

## 5. Regras de Negócio

### 5.1 Ciclos de Tanque Cheio

| ID | Regra |
|----|-------|
| N-01 | Registros ordenados cronologicamente pelo **Odômetro** |
| N-02 | Ciclo válido fecha entre dois abastecimentos com **Tanque cheio? = Sim** |
| N-03 | Abastecimentos parciais (**Não**) intermediários têm volume e custo acumulados até o próximo tanque cheio |
| N-04 | **km/L** = distância do ciclo ÷ volume total acumulado |
| N-05 | **R$/km** = custo total acumulado ÷ distância do ciclo |
| N-06 | Ciclos calculados sobre o histórico completo **antes** dos filtros de UI |

### 5.2 Classificação de Trechos (Viagem vs. Urbano)

| ID | Regra |
|----|-------|
| T-01 | Pontuação multi-sinal relativa às medianas do próprio combustível |
| T-02 | **Rendimento (km/L):** `+2` se ≥ 15% acima da mediana; `+1` se ≥ 7% acima |
| T-03 | **Intensidade (km/dia):** `+2` se ≥ 45 km/dia; `+1` se ≥ máx(30; 1,4 × mediana) |
| T-04 | **Distância do ciclo:** `+1` se ≥ 5% acima da mediana de distância |
| T-05 | **Uso urbano lento:** `-2` se duração ≥ 18 dias com < 30 km/dia |
| T-06 | **Classificação:** score ≥ 3 → Viagem; caso contrário → Urbano |
| T-07 | Ajuste manual permitido na coluna **Uso** da tabela de histórico (marcado com `*`, salvo em `localStorage`) |

### 5.3 Veredito e Simuladores

| ID | Regra |
|----|-------|
| V-01 | **Veredito principal:** combustível com menor R$/km médio no filtro ativo |
| V-02 | Economia projetada a cada 1.000 km em relação ao combustível mais caro |
| V-03 | **Equivalência real:** razão `km/L Etanol ÷ km/L Gasolina` do veículo (sem regra genérica de 70%) |
| V-04 | **Simulador de Preço na Bomba:** projeta R$/km para preços digitados usando km/L real do filtro |
| V-05 | **Simulador de Custo de Percurso:** `Distância × R$/km` usando **estritamente** os ciclos do tipo de trecho selecionado (Estrada ou Urbano), sem fallback para média geral |

---

## 6. Privacidade e Mascaramento

| ID | Requisito |
|----|-----------|
| S-01 | Nunca expor placa literal do veículo no HTML, metadados ou nomes de arquivo exibidos |
| S-02 | Padrões brasileiros (`AAA-XAXX`, `AAAXAXX`, `AAA-XXXX`, `AAAXXXX`) mascarados preservando o 1º caractere, os 2 últimos e a presença/ausência de hífen |
| S-03 | Formato resultante: `A**-**XX` (com hífen) ou `A****XX` (sem hífen) |

---

## 7. Interface e Visualização

### 7.1 Filtros

| ID | Requisito |
|----|-----------|
| F-01 | Filtro por **período** (data início / data fim) |
| F-02 | Filtro por **combustível** |
| F-03 | Filtro por **posto** |
| F-04 | Filtro por **tipo de uso** (Todos / Viagem / Urbano) |

### 7.2 Gráficos

| ID | Requisito |
|----|-----------|
| G-01 | 4 gráficos SVG puros: **R$/km**, **km/L**, **Preço/L**, **Gasto Mensal** |
| G-02 | Tooltips nativos com valores ao passar o mouse |
| G-03 | Botão **Expandir / Restaurar** em cada gráfico (tela cheia via overlay CSS) |
| G-04 | Restaurar por `Esc` ou clique no fundo do overlay |

### 7.3 Tabelas

| ID | Requisito |
|----|-----------|
| H-01 | **Comparativo de Postos:** ranking por preço médio e rendimento |
| H-02 | **Histórico completo:** paginado, ordenável, pesquisável, com coluna de ajuste manual de tipo de uso |

---

## 8. Layout do Arquivo .xls

O arquivo de importação deve conter uma aba chamada **Abastecimentos** com cabeçalho na linha 1:

| Coluna | Descrição | Formato |
|--------|-----------|---------|
| `Data` | Data do abastecimento | `dd/mm/aa` ou `dd/mm/aaaa` |
| `Odômetro` | Quilometragem | Inteiro (ex.: `50350`) |
| `Posto de combustível` | Nome do posto | Texto |
| `Custo total` | Valor total pago | Decimal (R$) — vírgula ou ponto |
| `Primeiro Combustível` | Tipo do combustível | `Etanol`, `Gasolina`, `Gasolina Aditivada`, etc. |
| `Preço` | Preço por litro | Decimal (R$/L) |
| `Volume` | Litros abastecidos | Decimal |
| `Custo` | Valor do combustível | Decimal (R$) |
| `Tanque cheio?` | Indica tanque cheio | `Sim` ou `Não` |
| `Motivo` | Motivo (opcional) | Texto |
| `Observação` | Observação (opcional) | Texto |

> **Nota:** O layout suporta até 3 combustíveis por abastecimento (Primeiro, Segundo, Terceiro), cada um com `Preço`, `Volume`, `Custo` e `Tanque cheio?`.

---

## 9. Restrições Técnicas

| ID | Restrição |
|----|-----------|
| R-01 | HTML autocontido — todo CSS, JS, SVG e lógica de parser embutidos no arquivo |
| R-02 | Sem dependências externas (CDN, npm, frameworks) |
| R-03 | Compatível com iframe do Google Sites (sandbox restritivo) |
| R-04 | `localStorage` sempre acessado via `try/catch` |
| R-05 | Template `.xls` gerado via função `buildTemplateXLS` no navegador (formato BIFF8/OLE2 com registro `DIMENSIONS`) |
