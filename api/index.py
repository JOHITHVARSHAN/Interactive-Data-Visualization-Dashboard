"""
api/index.py — Vercel serverless entry point.

Vercel's @vercel/python builder serves the WSGI `app` object from this file.
We import the Flask server that Dash exposes via `server = app.server`.
"""
import sys
import os

# Make sure the project root is on the Python path so all imports resolve.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import server as app  # `app` is what Vercel looks for (WSGI callable)
