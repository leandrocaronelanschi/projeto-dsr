# Encaminhamento inicial de manifestações municipais
## 1. Problema e motivação
No cenário fictício da Ouvidoria de Vale Azul, manifestações descrevem problemas municipais em texto livre. Relatos com vocabulários diferentes podem demandar o mesmo serviço. A sobreposição de assuntos e a falta de critérios explícitos podem gerar encaminhamentos inconsistentes e retrabalho. A classe investigada é a triagem de solicitações curtas em serviços com competências delimitadas. Um encaminhamento fixo ignora o conteúdo, enquanto uma regra que sempre escolhe o primeiro assunto oculta ambiguidades.
## 2. Questão e objetivos
Em um conjunto sintético de manifestações, regras lexicais com revisão de casos ambíguos alcançam maior concordância com os rótulos esperados que o encaminhamento fixo? Critérios em requisitos.md.
## 3. Método
Aplicamos a sequência de Peffers et al. (2007): caracterização do problema, definição dos objetivos, construção das regras, demonstração com exemplos, avaliação comparativa e comunicação neste repositório. A necessidade operacional fundamenta a relevância; a construção e o teste constituem o ciclo de projeto. As diretrizes de Hevner et al. (2004) orientam a ligação entre utilidade, avaliação e contribuição.
## 4. Artefato e demonstração
O método identifica serviços por termos normalizados e encaminha conflitos para análise humana. O programa Python instancia o método. “Retirar entulho” segue para limpeza; “buraco ao lado do poste” exige revisão. Consulte especificacao.md para o vínculo com o código.
## 5. Avaliação
O experimento artificial compara as regras com uma referência fixa nos mesmos relatos. Dados, procedimento, resultados e limitações estão em eval/.
## 6. Contribuição
Quadrante proposto: melhoria em relação ao procedimento fixo para um problema conhecido. O nível pretendido é um método com princípios de projeto de alcance limitado. A melhoria foi observada apenas no conjunto sintético. Transferência para outra prefeitura exige redefinir vocabulário, competências e critérios de ambiguidade e repetir a avaliação com rótulos independentes.
