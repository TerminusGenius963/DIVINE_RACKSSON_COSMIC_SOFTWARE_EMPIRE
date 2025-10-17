# quantum_business_alchemist/api.py - FastAPI app for Quantum Business Alchemist
from fastapi import FastAPI
from cosmic_core_framework.universal_logger import CosmicLogger
from cosmic_core_framework.cosmic_event_bus import _global_bus

app = FastAPI(title='Quantum Business Alchemist API')
logger = CosmicLogger('business')

@app.get('/health')
def health():
    logger.info('Business health check OK')
    return {'status':'ok','service':'business'}

@app.post('/payment')
def initiate_payment(phone: str, amount: float):
    logger.info(f'Initiating payment to {phone} for {amount}')
    _global_bus.publish('payment.initiated', {'phone': phone, 'amount': amount})
    return {'status':'initiated','phone':phone,'amount':amount}

# Subscribe to render events (example of cross-module reaction)
def on_render_started(payload):
    logger.info(f'Received render.started event: {payload} - may trigger marketing campaign')

_global_bus.subscribe('render.started', on_render_started)
