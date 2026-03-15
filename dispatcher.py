import os
import uuid
import sqlite3
from fastapi import FastAPI, Header, HTTPException, BackgroundTasks
from typing import Optional
import asyncio

app = FastAPI()

# Criação do banco de dados
DB_PATH = "payments.db"

# O SEU DISPATCHER (Lógica de Eventos) 
async def dispatcher_evento(tx_id: str, status: str):
    """
    Aqui o sistema 'despacha' a informação para outros lugares.
    Ex: Se status for 'PAGO', libera o curso para o aluno.
    """
    print(f"[EVENTO] Transação {tx_id} agora está: {status}")

async def internal_dispatcher(event_type: str, tx_id: str, data: dict):
    """
    Internal dispatcher for handling payment events.
    """
    print(f"[DISPATCHER] Event: {event_type}, Transaction: {tx_id}, Data: {data}")
    await dispatcher_evento(tx_id, event_type)

def save_transaction(tx_id, status, amount, description):
    raise NotImplementedError
    # Aqui você colocaria: enviar_email(), avisar_estoque(), etc.

@app.post("/Pagamentos")
async def create_payment(amount: float, bg_tasks: BackgroundTasks, api_key: str = Header(None)):
    tx_id = f"PAY-{uuid.uuid4().hex[:8]}"
    
    # Registrar no Banco
    save_transaction(tx_id, "PAGO", amount, "Pagamento via Webhook")
    
    # Dispatcher: Dispara evento de 'pagamento confirmado' em segundo plano
    bg_tasks.add_task(internal_dispatcher, "PAYMENT_CONFIRMED", tx_id, {"amount": amount})
    
    return {"status": "sucesso", "tx_id": tx_id}

@app.post("/Cancelar")
async def cancel_payment(tx_id: str, bg_tasks: BackgroundTasks, api_key: str = Header(None)):
    # Lógica de cancelamento no banco
    save_transaction(tx_id, "CANCELADO", 0.0, "Cancelamento solicitado")
    
    # Dispatcher: Notifica que a venda foi cancelada
    bg_tasks.add_task(internal_dispatcher, "PAYMENT_CANCELLED", tx_id, {"reason": "User request"})
    internal_dispatcher,
    
    return {"status": "cancelado", "tx_id": tx_id}

@app.post("/Estorno")
async def refund_payment(tx_id: str, amount: float, bg_tasks: BackgroundTasks, api_key: str = Header(None)):
    # Lógica de estorno
    save_transaction(tx_id, "ESTORNADO", amount, "Estorno realizado")
    
    # Dispatcher: Notifica financeiro sobre a saída de valor
    bg_tasks.add_task(internal_dispatcher, "PAYMENT_REFUNDED", tx_id, {"refund_amount": amount})
    
    return {"status": "estornado", "tx_id": tx_id}


                