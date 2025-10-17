# api_manager.py - centralized API manager for third-party integrations
import requests
from typing import Dict, Any

class APIManager:
    def __init__(self, credentials: Dict[str,str] = None):
        self.credentials = credentials or {}

    def call(self, provider: str, endpoint: str, method='GET', payload: Dict[str,Any]=None):
        # extremely simplified: extend per provider (TikTok, YouTube, M-Pesa)
        headers = {'Authorization': f"Bearer {self.credentials.get(provider+'_token','')}"}
        if method == 'GET':
            return requests.get(endpoint, headers=headers, params=payload)
        else:
            return requests.post(endpoint, headers=headers, json=payload)
