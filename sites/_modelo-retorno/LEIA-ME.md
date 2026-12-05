# Modelo · Retorno de ajustes

Apresentação "pedido → evidência" usada no retorno da Karolaine Ribeiro (04/12/2026).
Exemplo no ar: https://karolaine.reinventar.dev/retorno.html

- `build_retorno.py`: gera `retorno.html` (slides 1920×1080, identidade Reinventar). Edite as listas de tópicos, perguntas e pendências.
- `head.html` / `tail.html` / `logo.svg`: CSS, navegação e logo, copiados de `_modelo-apresentacao`.
- Prints em `img/*.webp` (Playwright, 1440×900, escala 1.5, sem cabeçalho fixo e sem a faixa de prévia).
- Saídas: `retorno.html` (online, noindex), versão com imagens embutidas e PDF (um print por slide).
