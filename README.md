# Triagem da Ouvidoria de Vale Azul · versão 1.0
Projeto didático de Design Science Research, Caminho A. O método sugere o encaminhamento de manifestações sobre iluminação, limpeza e vias. Casos ambíguos ou desconhecidos seguem para revisão. A avaliação utiliza somente dados sintéticos.
## Executar na raiz com Python 3.10 ou superior
    python -m pip install pytest
    python -m pytest
    python -m eval.avaliar
## Decisões registradas
1. Usar um vocabulário explícito para que as regras possam ser auditadas.
2. Comparar palavras completas para evitar correspondências acidentais dentro de outras palavras.
3. Reservar ambiguidades à análise humana porque diferentes serviços podem ser responsáveis.
4. Usar uma referência fixa para tornar verificável o ganho sobre uma política simples.
## Organização
docs/ contém o relato, os requisitos e os exemplos de especificação. src/ implementa a triagem. tests/ verifica as regras. eval/ contém os dados, o protocolo, a avaliação executável e a discussão dos resultados.
