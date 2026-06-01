Desafio Técnico - Integração API Aladdin

Este projeto consiste em uma API REST desenvolvida em Python com o framework Django e Django REST Framework (DRF). O objetivo principal é integrar e unificar os dados de preços de tapetes externos fornecidos pela API do Aladdin, adicionando metadados de consulta.

Tecnologias e Ferramentas Utilizadas

Python 3.14+
Django 6.0+
Django REST Framework (DRF)
drf-spectacular (Documentação OpenAPI/Swagger)
Requests (Consumo de API Externa)

Funcionalidades Implementadas

Endpoint Principal: A rota GET /api/precos/?data=YYYY-MM-DD consome a API do Aladdin e retorna os dados unificados.

Tratamento de Erros: Validação de parâmetros obrigatórios (Erro 400) e resiliência caso a API externa esteja indisponível (Erro 503).

Documentação Interativa: Interface Swagger disponível para testes direto pelo navegador.

Testes Automatizados: Testes unitários com o uso de Mocks para isolamento de requisições.


Como Executar o Projeto Localmente
Siga os passos abaixo para clonar, configurar e rodar a aplicação na sua máquina.

1. Clonar o Repositório
Para baixar o projeto, use o comando git clone seguido do link do repositório:
    git clone https://github.com/marianabzs/Desafio-Alladin

Depois, entre na pasta do projeto com o comando:
    cd desafio-aladdin

2. Configurar o Ambiente Virtual (Venv)
Crie e ative a caixa isolada de dependências do Python. No Windows (PowerShell), execute:

python -m venv .venv
.venv\Scripts\Activate.ps1

3. Instalar as Dependências
Com o ambiente ativo, instale todos os pacotes necessários que estão listados no arquivo de requerimentos:
pip install -r requirements.txt

4. Rodar as Migrações do Banco de Dados
Para preparar a base do Django, execute o comando de migração:
python manage.py migrate

5. Iniciar o Servidor de Desenvolvimento
Para colocar a API para rodar localmente, execute:
python manage.py runserver

O servidor estará disponível no endereço padrão do ambiente local.

Como Testar a Aplicação
Rodando os Testes Unitários
    Para validar os cenários de sucesso, ausência de parâmetros e falha na API parceira de forma automatizada, use o comando de testes do Django:
    python manage.py test

Acessando a Documentação (Swagger)
    Com o servidor de desenvolvimento rodando, você pode acessar a interface interativa diretamente pelo seu navegador para testar os endpoints em tempo real. Basta navegar até o endereço da API adicionando /api/docs/ ao final da URL local.

Desenvolvido por Mariana.