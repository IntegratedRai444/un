#!/usr/bin/env python3
"""
SatyaAI Cyber Intelligence Platform - Python Backend
Production-ready Flask application with comprehensive security features
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)