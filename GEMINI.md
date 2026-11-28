# Painel Carango — Guia do Projeto

## Visão Geral
Projeto composto por páginas HTML autocontidas (sem dependências externas de CDN, CSS ou JS) destinadas à publicação no **Google Sites** (via incorporação de código / iframe), para análise de abastecimentos exportados do aplicativo **Carango** (`.xls`).

> **Restrição importante:** Não converter esta pasta em um repositório Git (`git init`), salvo solicitação explícita do usuário.

## Arquivos do Workspace
- [index.html](file:///home/rseidel/workspace_git/painel_carango/index.html) — Página **Início** para o Google Sites. Apresenta de forma sucinta os recursos do painel, dá crédito ao app Carango (`https://play.google.com/store/apps/details?id=br.com.carango&hl=pt_BR`) e contém a seção expansível **Metodologia, Regras e Detalhamento dos Cálculos** (com rolagem automática ao abrir), especificação do layout `.xls` e botão **Baixar Template .xls** (`buildTemplateXLS`, gerando arquivo BIFF8/OLE2 válido com registro `DIMENSIONS`).
- [painel_consumo.html](file:///home/rseidel/workspace_git/painel_carango/painel_consumo.html) — Página **Painel Consumo** para o Google Sites. Painel interativo completo com dados iniciais embutidos e importação local de novos arquivos `.xls`/`.csv`.
- [RBC4C57_2026-11-28_07-27-08.xls](file:///home/rseidel/workspace_git/painel_carango/RBC4C57_2026-11-28_07-27-08.xls) — Exportação de referência do app Carango (formato binário `CDFV2 Microsoft Excel` / BIFF8, aba `Abastecimentos`).

## Regras de Negócio e Arquitetura
1. **Autocontido e Compatível com Google Sites**:
   - Todo CSS, JS, gráficos (SVG puro com tooltips) e parser `.xls` (`parseXLS` para CDFV2/OLE2 + BIFF8) ficam embutidos diretamente nos arquivos HTML.
   - Acesso ao `localStorage` protegido por `try/catch` para funcionar normalmente mesmo em iframes com restrições de sandbox.
2. **Privacidade e Mascaramento de Placa**:
   - Nunca expor a placa literal do veículo no HTML, nos metadados ou em nomes de arquivos exibidos.
   - Padrões brasileiros (`AAA-XAXX`, `AAAXAXX`, `AAA-XXXX`, `AAAXXXX`) são mascarados preservando o primeiro caractere, os dois últimos e a presença ou ausência de hífen: `A**-**XX` ou `A****XX`.
3. **Cálculo de Ciclos de Tanque Cheio**:
   - Os registros são ordenados cronologicamente pelo `Odômetro`.
   - `km/L` e `R$/km` são calculados **antes dos filtros** entre dois abastecimentos com `Tanque cheio? = Sim`, acumulando volume e custo de eventuais abastecimentos parciais (`Não`) intermediários.
4. **Classificação de Trechos (Viagem vs. Urbano)**:
   - Pontuação multi-sinal relativa às medianas do próprio combustível (`score >= 3` = `Viagem`): combina rendimento (`km/L`), intensidade (`km/dia`), distância do ciclo e penalidade para uso urbano lento (`>= 18 dias` com `< 30 km/dia`).
   - Permite alternância manual na coluna **Uso** da tabela de histórico (salva em `localStorage`).
5. **Simuladores e Gráficos**:
   - **Veredito Principal**: destaca o combustível de menor `R$/km` no filtro ativo e a economia por 1.000 km.
   - **Simulador de Preço na Bomba** e **Simulador de Custo de Percurso** (usando estritamente a média de `R$/km` e `km/L` do tipo de trecho selecionado: `Viagem (Estrada)` ou `Urbano`, sem *fallback* para média geral).
   - **4 Gráficos SVG** (`R$/km`, `km/L`, `Preço/L`, `Gasto Mensal`), cada um com botão **Expandir / Restaurar** em tela cheia via overlay CSS (`Esc` ou clique no fundo também restauram).
