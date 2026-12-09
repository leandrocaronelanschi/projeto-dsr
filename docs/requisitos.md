# Objetivos e requisitos
O1: acertar pelo menos 75% dos encaminhamentos no conjunto de avaliação e superar a referência fixa. O2: enviar para revisão todos os exemplos de teste sem assunto reconhecido ou com assuntos conflitantes.
- R-01 (O1): variações de acento e caixa devem gerar a mesma decisão.
- R-02 (O1): havendo termos de um único serviço, devolver esse serviço.
- R-03 (O2): havendo termos de dois serviços, devolver revisão.
- R-04 (O2): sem termos conhecidos, inclusive em texto vazio, devolver revisão.

## Princípios
Para manter a consistência em relatos curtos com grafias variadas, comparar palavras inteiras normalizadas (R-01/02), pois acentos e caixa não determinam competência administrativa.
Para reduzir atribuições arbitrárias em uma ouvidoria com serviços distintos, reservar conflitos e ausência de indícios à revisão humana (R-03/04), pois a ordem das palavras não informa qual serviço deve assumir o caso.
