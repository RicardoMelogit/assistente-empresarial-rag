# Assistente Empresarial baseado em RAG

## Sobre o projeto

Este projeto consiste no desenvolvimento de um assistente de inteligência
artificial baseado na arquitetura RAG (Retrieval-Augmented Generation),
capaz de consultar documentos, recuperar informações relevantes e gerar
respostas contextualizadas utilizando modelos de linguagem (LLMs).

O objetivo é demonstrar como a inteligência artificial generativa pode
ser integrada a bases de conhecimento específicas, permitindo a consulta
de informações empresariais de forma mais rápida e objetiva.

Para esta implementação, foram utilizados documentos relacionados aos
seguros e benefícios de diferentes categorias de cartões:

- Gold
- Platinum
- Standard

Apesar de utilizar documentos relacionados a seguros como caso de uso,
a arquitetura pode ser adaptada para diferentes segmentos de negócio,
de acordo com suas necessidades e bases de conhecimento.

## Problema de negócio

Empresas frequentemente possuem grandes volumes de informações
distribuídas em documentos, manuais, contratos, regulamentos e
procedimentos internos.

A consulta manual dessas informações pode demandar tempo e dificultar
a localização de conteúdos específicos.

A proposta deste projeto é utilizar inteligência artificial para
facilitar o acesso a essas informações por meio de perguntas em
linguagem natural, recuperando conteúdos relevantes antes de gerar
uma resposta.

## Objetivos

- Processar múltiplos documentos PDF.
- Construir uma base de conhecimento vetorial.
- Realizar buscas semânticas.
- Recuperar informações relevantes para cada consulta.
- Gerar respostas contextualizadas com inteligência artificial.
- Reduzir o risco de respostas sem fundamentação documental.
- Demonstrar uma arquitetura adaptável a diferentes negócios.

## O que é RAG?

RAG (Retrieval-Augmented Generation), ou Geração Aumentada por
Recuperação, é uma arquitetura que combina a recuperação de informações
de uma base de conhecimento externa com a capacidade de geração de
respostas de um modelo de linguagem.

Em vez de depender exclusivamente do conhecimento adquirido durante
o treinamento do modelo, a aplicação recupera informações relevantes
dos documentos e fornece esse conteúdo como contexto para a geração
da resposta.

## Arquitetura do projeto

A arquitetura foi dividida em duas etapas principais: processamento
dos documentos e recuperação de informações para geração de respostas.

### 1. Processamento dos documentos

```mermaid
flowchart TD
    A[Documentos PDF] --> B[PyPDFLoader]
    B --> C[Divisão dos documentos em chunks]
    C --> D[OpenAI Embeddings]
    D --> E[Índice vetorial FAISS]
```

Nesta etapa, os documentos são carregados, divididos em pequenos
trechos e transformados em representações vetoriais por meio de
um modelo de embeddings.

Os vetores são armazenados em um índice FAISS, permitindo a
realização de buscas por similaridade semântica.

### 2. Recuperação e geração de respostas

```mermaid
flowchart TD
    A[Pergunta do usuário] --> B[Retriever]
    B --> C[Busca semântica no FAISS]
    C --> D[Recuperação dos trechos relevantes]
    D --> E[Construção do contexto]
    E --> F[Prompt + Pergunta + Contexto]
    F --> G[Modelo de linguagem]
    G --> H[Conversão da resposta para texto]
    H --> I[Resposta ao usuário]
```

Quando uma pergunta é realizada, o sistema busca os trechos mais
relevantes na base vetorial.

Esses trechos são utilizados como contexto para o modelo de linguagem,
que recebe a orientação de responder utilizando exclusivamente as
informações fornecidas.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento da aplicação |
| LangChain | Integração dos componentes da arquitetura RAG |
| OpenAI | Integração com modelos de linguagem e embeddings |
| GPT-4o-mini | Geração das respostas |
| FAISS | Indexação vetorial e busca por similaridade |
| PyPDF | Leitura dos arquivos PDF |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| LCEL | Composição da cadeia de processamento |

## Configurações da arquitetura

| Parâmetro | Configuração |
|---|---|
| Modelo de linguagem | GPT-4o-mini |
| Temperatura | 0.5 |
| Tamanho dos chunks | 1000 caracteres |
| Sobreposição dos chunks | 100 caracteres |
| Quantidade de trechos recuperados | 2 |
| Índice vetorial | FAISS |
| Formato dos documentos | PDF |

## Estrutura do projeto

```text
assistente-empresarial-rag/
│
├── documentos/
│   ├── GTB_gold_Nov23.pdf
│   ├── GTB_platinum_Nov23.pdf
│   └── GTB_standard_Nov23.pdf
│
├── main_rag.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado, caso utilize a clonagem do repositório.
- Chave de API da OpenAI.
- Documentos PDF para compor a base de conhecimento.

### 2. Acessar o diretório do projeto

Após obter os arquivos do repositório, acesse a pasta do projeto
pelo terminal.

```bash
cd assistente-empresarial-rag
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativação no Windows utilizando Git Bash:

```bash
source .venv/Scripts/activate
```

Ativação no Linux ou macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar a chave da API

Crie um arquivo chamado `.env` na raiz do projeto e adicione
sua chave da API da OpenAI.

```env
OPENAI_API_KEY=sua_chave_aqui
```

A chave da API não deve ser compartilhada ou publicada no GitHub.

A utilização dos modelos de linguagem e embeddings pode gerar
custos de acordo com o consumo da API.

### 6. Adicionar os documentos

Insira os arquivos PDF na pasta `documentos`.

Caso sejam utilizados outros documentos, altere a lista `arquivos`
no código Python, informando os respectivos caminhos.

```python
arquivos = [
    "documentos/documento1.pdf",
    "documentos/documento2.pdf",
    "documentos/documento3.pdf"
]
```

### 7. Executar a aplicação

```bash
python main_rag.py
```

## Exemplos de consultas

Considerando os documentos utilizados neste projeto, algumas
perguntas que podem ser realizadas são:

- Quais são os benefícios do cartão Gold?
- Quais são as coberturas do cartão Platinum?
- Como devo proceder em caso de roubo de um produto comprado?
- Quais documentos são necessários para solicitar uma indenização?
- Quais são as condições para utilização do seguro?

Para realizar uma nova consulta, basta alterar a pergunta enviada
para a função `responder`.

```python
print(responder("Quais são os benefícios do cartão Gold?"))
```

## Aplicabilidade em diferentes negócios

A arquitetura pode ser adaptada para diferentes segmentos,
substituindo os documentos e ajustando as instruções fornecidas
ao modelo de linguagem.

| Segmento | Possível aplicação |
|---|---|
| Bancos | Consulta de contratos, tarifas e benefícios |
| Seguradoras | Consulta de apólices e coberturas |
| Varejo | Consulta de produtos e políticas comerciais |
| Recursos Humanos | Consulta de normas internas e benefícios |
| Logística | Consulta de procedimentos operacionais |
| Indústria | Consulta de manuais técnicos |
| Cobrança | Consulta de políticas e regras de negociação |
| Tecnologia | Consulta de documentação técnica |
| Atendimento | Consulta de informações para suporte ao cliente |

## Limitações da versão atual

Esta versão representa uma implementação inicial da arquitetura RAG.

- O índice vetorial é reconstruído a cada execução.
- A aplicação processa apenas documentos PDF.
- A consulta é realizada diretamente pelo código Python.
- Não possui memória conversacional.
- Não possui filtros por categoria de documento.
- Não apresenta as fontes e páginas utilizadas nas respostas.
- Não possui métricas automatizadas de avaliação das respostas.
- A qualidade das respostas depende dos documentos e dos trechos
  recuperados durante a busca.

As instruções fornecidas ao modelo ajudam a reduzir o risco de
respostas incorretas, mas não garantem a ausência de alucinações.

## Próximas etapas

Como evolução do projeto, pretendo implementar:

- Persistência do índice vetorial.
- Processamento de diferentes formatos de documentos.
- Identificação das fontes utilizadas nas respostas.
- Recuperação de informações utilizando filtros de metadados.
- Técnicas avançadas de RAG.
- Busca híbrida.
- Reranking.
- Memória conversacional.
- Interface para interação com o usuário.
- Avaliação e monitoramento das respostas.
- Integração com LangGraph.
- Evolução para uma arquitetura de agentes de inteligência artificial.

## Conhecimentos aplicados

Durante o desenvolvimento deste projeto, foram aplicados conceitos de:

- Inteligência artificial generativa.
- Large Language Models (LLMs).
- Engenharia de prompts.
- Processamento de documentos.
- Embeddings.
- Representação vetorial de textos.
- Busca semântica.
- Recuperação de informações.
- Arquitetura RAG.
- Composição de pipelines de inteligência artificial.
- Integração com APIs.
- Gerenciamento de variáveis de ambiente.

## Status do projeto

Em desenvolvimento.

Este projeto faz parte do meu processo de formação em Engenharia
de LLMs e Agentes de Inteligência Artificial, com foco na aplicação
dessas tecnologias na resolução de problemas de negócio.

## Autor

Ricardo Oliveira Melo

Estudante de tecnologia com foco em Dados, Inteligência Artificial,
Engenharia de LLMs e desenvolvimento de soluções aplicadas a negócios.