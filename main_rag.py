import os
from itertools import chain

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Carrega as variáveis de ambiente e recupera a chave da API da OpenAI
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Configura o modelo de linguagem que será utilizado para gerar as respostas
modelo = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.5,
    api_key=api_key
)

# Inicializa o modelo de embeddings para transformar textos
# em representações vetoriais
embeddings = OpenAIEmbeddings()

# Define os documentos que serão utilizados como base de conhecimento
arquivos = [
    "documentos/GTB_gold_Nov23.pdf",
    "documentos/GTB_platinum_Nov23.pdf",
    "documentos/GTB_standard_Nov23.pdf"
]

# Carrega todos os arquivos PDF e reúne seus conteúdos em uma única lista
documentos = list(chain.from_iterable(
    PyPDFLoader(arquivo).load() for arquivo in arquivos
))


# Divide os documentos em trechos de até 1000 caracteres,
# mantendo uma sobreposição de 100 caracteres para preservar o contexto
pedacos = RecursiveCharacterTextSplitter(
    chunk_size=1000, chunk_overlap=100
).split_documents(documentos)

# Gera os embeddings dos trechos e armazena os vetores no índice FAISS
# Configura a recuperação dos dois trechos mais relevantes para cada pergunta
dados_recuperados = FAISS.from_documents(
    pedacos, embeddings
).as_retriever(search_kwargs={"k":2})

# Define o prompt que orienta o modelo a responder
# utilizando exclusivamente as informações recuperadas dos documentos
prompt_consulta_seguro = ChatPromptTemplate.from_messages(
    [
        ("system", "responda usando exclusivamente o conteúdo fornecido"),
        ("human", "{query}\n\nContexto: \n{contexto}\n\nResposta:")
    ]
)

# Cria uma cadeia que conecta o prompt, o modelo de linguagem
# e o conversor da resposta para texto
cadeia = prompt_consulta_seguro | modelo | StrOutputParser()

# Função responsável por receber a pergunta e retornar a resposta
def responder(pergunta:str):

    # Recupera os trechos mais relevantes para a pergunta realizada
    trechos = dados_recuperados.invoke(pergunta)

    # Reúne o conteúdo dos trechos recuperados em um único contexto
    contexto = "\n\n".join(um_trecho.page_content for um_trecho in trechos )

    # Envia a pergunta e o contexto recuperado para a cadeia
    return cadeia.invoke({
        "query": pergunta, "contexto":contexto
    })

# Realiza uma consulta de teste e apresenta a resposta em letras maiúsculas
print(responder("Como devo proceder caso tenha um item comprado roubado caso em tenha um cartão gold?").upper())