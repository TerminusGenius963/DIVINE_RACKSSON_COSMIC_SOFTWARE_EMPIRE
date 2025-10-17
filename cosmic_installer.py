#!/usr/bin/env python3
"""cosmic_installer.py - updated with docker-compose guidance"""
import os, subprocess, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent

def print_help():
    print('Installer will set up venv and DB. To run services in containers, use: docker-compose up --build')


if __name__ == '__main__':
    print('Cosmic Installer (updated).')
    print_help()
