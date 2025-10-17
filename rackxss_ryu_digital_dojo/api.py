# rackxss_ryu_digital_dojo/api.py - FastAPI app for Rackxss Ryu Digital Dojo
from fastapi import FastAPI
from cosmic_core_framework.universal_logger import CosmicLogger
from cosmic_core_framework.cosmic_event_bus import _global_bus

app = FastAPI(title='Rackxss Ryu Digital Dojo API')
logger = CosmicLogger('dojo')

@app.get('/health')
def health():
    logger.info('Dojo health check OK')
    return {'status':'ok','service':'dojo'}

@app.post('/analyze')
def analyze_motion_dummy(frames: list):
    logger.info('Received motion analysis request with %d frames' % len(frames))
    # publish event
    _global_bus.publish('motion.requested', {'frames': len(frames)})
    return {'quality':0.85,'tips':['raise left arm','soften knees']}

# Example subscriber to payments: give student a reward on payment
def on_payment_initiated(payload):
    logger.info(f'Payment initiated: {payload} - rewarding student with dojo points')

_global_bus.subscribe('payment.initiated', on_payment_initiated)
