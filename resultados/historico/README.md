# Resultados históricos da replicação e valores publicados

Estes arquivos foram extraídos das saídas salvas no notebook local de replicação, em Python 3.14.3. A validação das cinco configurações individuais e do modelo completo e a avaliação final foram executadas com `random_state=None`. O notebook original registra também dois experimentos preliminares com semente 42.

| Arquivo | Conteúdo |
| --- | --- |
| [`cobertura_ontopt.csv`](cobertura_ontopt.csv) | Cobertura do vocabulário do treino antes e depois do stemming, correspondente à Tabela 1. |
| [`validacao.csv`](validacao.csv) | Pearson e MSE no conjunto de validação. |
| [`teste.csv`](teste.csv) | Pearson e MSE do modelo completo no teste. |
| [`execucao_notebook.txt`](execucao_notebook.txt) | Saídas textuais originais das células, incluindo instalação, avisos, experimentos preliminares, avaliação e exemplo de expansão semântica. Os caminhos locais específicos da máquina foram abreviados. |
| [`tabela_1_artigo.csv`](tabela_1_artigo.csv) | Contagens e percentuais de cobertura informados na Tabela 1, página 36. |
| [`tabela_2_artigo.csv`](tabela_2_artigo.csv) | Métricas e posições na validação informadas na Tabela 2, página 37. Os nomes das features seguem o notebook. |
| [`tabela_3_artigo.csv`](tabela_3_artigo.csv) | Métricas e posições no teste informadas na Tabela 3, página 37. A primeira linha é do modelo do artigo. As demais são do comparativo com os participantes do ASSIN 2. |

Os CSVs da replicação conservam a precisão exibida nas células. O log identifica cada saída pela posição da célula e pelo contador de execução registrados no notebook original. Os logs dos autores do artigo não acompanham os arquivos recebidos. A referência para os três CSVs publicados é o [artigo na ACL Anthology](https://aclanthology.org/2023.stil-1.3/), disponível também no [PDF local](../../Artigo.pdf).

As frases de exemplo no log são do [corpus ASSIN 2](https://huggingface.co/datasets/nilc-nlp/assin2), de Livy Real, Erick Fonseca e Hugo Gonçalo Oliveira.
