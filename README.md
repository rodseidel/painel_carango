# Painel Carango — Combustível e Consumo

Painel interativo e autocontido para análise de abastecimentos exportados do [app Carango](https://play.google.com/store/apps/details?id=br.com.carango&hl=pt_BR). Descobre qual combustível é mais vantajoso, simula custos e apresenta gráficos de evolução — tudo 100% no navegador, sem envio de dados a servidores.

## Screenshots

- Full-page screenshots are stored in `example/`:
  - `example/full_index.png` – Página Início inteira
  - `example/full_painel_consumo.png` – Painel Consumo inteiro

| Página Início | Painel Consumo |
|:---:|:---:|
| ![Página Início](example/inicio.png) | ![Painel Consumo](example/painel_consumo.png) |

## Funcionalidades

| # | Recurso | Descrição |
|---|---------|-----------|
| 1 | **Veredito de Custo-Benefício** | Compara combustíveis pelo menor **R$/km** real e projeta economia a cada 1.000 km. Calcula a equivalência real Etanol ÷ Gasolina do veículo. |
| 2 | **Simuladores** | *Preço na Bomba*: informe preços atuais e veja o R$/km projetado. *Custo de Percurso*: estime gasto total por tipo de trecho (Estrada/Urbano). |
| 3 | **Filtros e Trechos** | Filtre por período, combustível, posto e tipo de uso. Classificação automática Viagem vs. Urbano com ajuste manual. |
| 4 | **Gráficos e Postos** | 4 gráficos SVG interativos (R$/km, km/L, Preço/L, Gasto Mensal) com expansão em tela cheia. Ranking de postos por preço e rendimento. |
| 5 | **Importação Local** | Importe `.xls` (BIFF8/OLE2) ou `.csv` direto no navegador. Dados ficam apenas em `localStorage`. |
| 6 | **Privacidade** | Placas brasileiras mascaradas automaticamente (`A**-**XX` / `A****XX`). |

## Estrutura do Repositório

```
painel_carango/
├── index.html                        # Página Início (cards de funcionalidades, metodologia, template .xls)
├── painel_consumo.html               # Painel interativo completo
├── template/
│   └── modelo_abastecimentos_carango.xls  # Template .xls pronto para uso
├── GEMINI.md                         # Guia técnico do projeto (regras de negócio e arquitetura)
├── CLAUDE.md                         # Redirecionamento para GEMINI.md
├── PRODUCT-REQUIREMENTS.md           # Requisitos do produto
└── .gitignore                        # Ignora .xls raiz (dados pessoais), permite template/
```

## Como Usar

### Publicação no Google Sites

1. No Google Sites, crie duas páginas com navegação superior: **Início** e **Painel Consumo**.
2. Incorpore `index.html` na página Início e `painel_consumo.html` na página Painel Consumo via **Incorporar código** (iframe).

### Uso Local

Abra `painel_consumo.html` diretamente no navegador. Para atualizar os dados, clique em **Importar .xls** e selecione uma exportação do app Carango.

### Template de Importação

Se você não usa o app Carango, baixe o template em `template/modelo_abastecimentos_carango.xls` (ou pelo botão na página Início) e preencha manualmente seguindo o layout documentado na seção de Metodologia.

## Requisitos Técnicos

- **Navegador moderno** com JavaScript habilitado (Chrome, Firefox, Edge, Safari).
- **Sem dependências externas**: nenhum CDN, framework ou servidor — tudo embutido nos HTMLs.
- **Compatível com iframes**: `localStorage` acessado via `try/catch` para funcionar dentro do sandbox do Google Sites.

## Licença

Projeto pessoal. Os dados de abastecimento (`.xls` na raiz) são privados e não versionados.
