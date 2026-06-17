# Desafio de Integração - Automação B2BFlow

Projeto para automação de disparo de mensagens via WhatsApp integrando um banco de dados Supabase com a Z-API.

Tecnologias Utilizadas
- Python 3.10+: Linguagem principal para a lógica de negócio.
- Supabase: Banco de dados relacional (PostgreSQL) para armazenamento de contatos.
- Z-API: API de mensageria para integração com WhatsApp.
- Requests: Biblioteca para requisições HTTP.
- Dotenv: Gerenciamento de variáveis de ambiente.

1. Setup da Tabela (Supabase)
Para que o código funcione, é necessário criar a tabela de contatos no Supabase. 
1. Abra o arquivo `database.sql` presente neste repositório.
2. Copie todo o código.
3. Cole e execute no SQL Editor do seu painel do Supabase.

2. Variáveis de Ambiente (.env)
Crie um arquivo chamado exatamente `.env` na raiz do seu projeto e preencha com as suas credenciais:

```text
SUPABASE_URL=sua_url_do_supabase
SUPABASE_KEY=sua_chave_do_supabase
ZAPI_INSTANCE_ID=seu_instance_id_da_zapi
ZAPI_TOKEN=seu_token_da_zapi
ZAPI_CLIENT_TOKEN=seu_client_token_de_seguranca

Com o Python instalado, abra o terminal na pasta do projeto e execute os comandos abaixo:

Instale as dependências necessárias:
pip install -r requirements.txt

Execute o script:
python main.py