# DIO Docker Project

Projeto em Flask com banco MySQL e uma camada de webserver com Nginx + WAF.

O objetivo é subir toda a aplicação usando Docker Compose, sem precisar configurar cada serviço manualmente.

## Estrutura

- `app/`: aplicação Flask
- `db/`: schema inicial do banco
- `docker/`: Dockerfiles e `docker-compose.yml`
- `nginx/`: configuração do Nginx e do WAF

## Serviços no Docker Compose

- `app`: executa a API Flask na porta `5000`
- `webserver`: expõe o Nginx na porta `80` e faz proxy para a aplicação
- `db`: executa o MySQL na porta `3306`

## Pré-requisitos

- Docker
- Docker Compose

## Variáveis de ambiente

O arquivo `app/.env` deve conter as credenciais do banco. Exemplo:

```env
DATABASE_USER=root
DATABASE_PASSWORD=password
DATABASE_HOST=db
DATABASE_PORT=3306
DATABASE_NAME=alunos
```

## Como executar

1. Acesse a pasta `docker/`.
2. Suba os containers com:

```bash
docker compose up --build
```

3. Acesse a aplicação pelo Nginx em `http://localhost`.

## Portas expostas

- `http://localhost`: Nginx com WAF
- `http://localhost:5000`: aplicação Flask diretamente
- `localhost:3306`: MySQL

## Banco de dados

O schema inicial está em `db/schema.sql` e cria a tabela `alunos_id`.

## Observações

- O Nginx está configurado para encaminhar as requisições para a aplicação Flask.
- O WAF fica em `nginx/waf.conf`.
- Se você alterar o nome do banco ou as credenciais, atualize também o arquivo `app/.env`.
