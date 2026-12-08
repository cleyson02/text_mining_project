# Replicação de similaridade textual com Onto.PT

Este projeto implementa os experimentos de similaridade semântica do artigo *Semantic Textual Similarity: In Defense of Wordnet-Based Methods*, de Eduardo Corrêa Gonçalves, STIL 2023. O artigo está em `Artigo.pdf`. [Publicação](https://aclanthology.org/2023.stil-1.3/)

## Instalação

Use Python 3.12. Na raiz do projeto, crie e ative um ambiente virtual e instale as dependências.

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/obter_dados.py
python -m jupyter lab
```

Linux ou macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/obter_dados.py
python -m jupyter lab
```

Abra `Projeto_Mineração_de_Texto.ipynb` no Jupyter e execute todas as células em ordem, a partir da raiz do projeto. A primeira execução baixa os recursos `stopwords` e `rslp` do NLTK e exige internet. Selecione o kernel Python do ambiente virtual.

## Dados e resultados

O script obtém as três partições ASSIN 2 e verifica os hashes. O Onto.PT v0.6 acompanha o projeto. Origem, licença, detalhes e caminhos estão em [dados/README.md](dados/README.md). O notebook gera os dados processados em `dados/preprocessados/`.

As tabelas de cobertura, validação, teste e previsões são gravadas em `resultados/execucao/`. Os resultados preservados da execução anterior e as tabelas publicadas estão em [resultados/historico/](resultados/historico/README.md). O notebook exibe as comparações com o artigo. Os logs originais dos autores do artigo não estavam disponíveis nos arquivos fornecidos.

O experimento usa cinco atributos e modelos MLP. O artigo não informa todas as versões e detalhes necessários para uma reprodução exata. A execução histórica apresentou diferença relevante na avaliação isolada dos hiperônimos. As métricas também variam com a inicialização aleatória. Ajuste `RANDOM_STATE` no notebook para `42` para resultados repetíveis nesta configuração.

O `.gitignore` exclui o ambiente virtual, caches, dados baixados, dados derivados e novas saídas. Execute o script de dados após clonar o repositório.
