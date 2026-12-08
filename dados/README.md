# Dados dos experimentos

Na raiz do projeto, execute `python scripts/obter_dados.py`. O script verifica todos os arquivos por SHA-256 e aproveita as cópias locais quando correspondem às versões esperadas. É preciso ter acesso à internet no primeiro download.

## ASSIN 2

O notebook usa os arquivos Parquet do NILC na revisão `0ff9c86779e06855536d8775ce5550550e1e5a2d`. O script baixa esses três arquivos sem alterar o conteúdo e os salva em `dados/originais/assin2/`.

| Arquivo local | Partição | Pares |
| --- | --- | ---: |
| `train.parquet` | Treino | 6.500 |
| `validation.parquet` | Validação | 500 |
| `test.parquet` | Teste | 2.448 |

A licença da base consta como `unknown` no catálogo do NILC. As cópias brutas e pré-processadas são obtidas localmente. A equipe do ASSIN 2 disponibiliza os XML originais no site do evento. [Revisão usada no Hugging Face](https://huggingface.co/datasets/nilc-nlp/assin2/tree/0ff9c86779e06855536d8775ce5550550e1e5a2d) · [Site oficial do ASSIN 2](https://sites.google.com/view/assin2/)

Referência do corpus. Livy Real, Erick Fonseca e Hugo Gonçalo Oliveira. *The ASSIN 2 shared task: a quick overview*. PROPOR, 2020. [Publicação](https://doi.org/10.1007/978-3-030-41505-1_40)

## Onto.PT v0.6

O notebook usa `OntoPT/OntoPTv0.6.n3` (26,3 MB) para extrair sinônimos e hiperônimos. O recurso e os créditos acompanham o projeto. Se precisar restaurá-los, o script baixa o ZIP oficial em notação N3. Para usar um ZIP já baixado, execute `python scripts/obter_dados.py --arquivo-ontopt CAMINHO_DO_ZIP`. [Página de downloads](https://ontopt.dei.uc.pt/index.php?sec=downloads) · [ZIP oficial](https://ontopt.dei.uc.pt/recursos/OntoPTv0.6_n3.zip)

Distribuído pela Universidade de Coimbra sob a licença CC BY 3.0. A referência indicada pelos autores é Hugo Gonçalo Oliveira e Paulo Gomes. *Integrating lexical-semantic knowledge to build a public lexical ontology for Portuguese*. NLDB, 2012. [Créditos da distribuição](../OntoPT/LEIAME.txt) · [Licença CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

## Dados pré-processados

Execute o notebook a partir da raiz do projeto para gerar os dados em `dados/preprocessados/`. As etapas incluem normalização, tokenização, remoção de stopwords, stemming com RSLP e cálculo dos atributos dos pares de sentenças.
