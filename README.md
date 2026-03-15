# Payment Webhook API & Dispatcher

Esta API foi desenvolvida para gerenciar o ciclo de vida de transações financeiras, atendendo aos requisitos de configuração de **Webhooks** para os estados de: **Pagamento**, **Cancelamento** e **Estorno**.

O projeto foca em integridade de dados e processamento assíncrono de eventos internos (Dispatcher).

## Tecnologias Utilizadas
* **Linguagem:** Python 3.x
* **Framework:** FastAPI (Alta performance e documentação automática)
* **Servidor ASGI:** Uvicorn
* **Banco de Dados:** SQLite (Persistência local leve)
* **Arquitetura:** Event-Driven (uso de Background Tasks para o Dispatcher)

## Funcionalidades
- **Registro de Transação:** Criação de TX-ID único via UUID.
- **Dispatcher Interno:** Sistema que dispara eventos internos após a confirmação de cada status.
- **Fluxo Completo:** Suporte para atualização de status (PAGO -> ESTORNADO).
- **Segurança:** Validação de acesso via API Key no Header.

## Como Rodar o Projeto
1. Instale as dependências: `pip install fastapi uvicorn`
2. Inicialize o banco de dados: `python init_db.py`
3. Inicie o servidor: `uvicorn dispatcher:app --reload`
4. Acesse a documentação interativa em: `http://127.0.0.1:8000/docs`