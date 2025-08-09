#!/usr/bin/env python3
"""
CLI Runner

Скрипт для запуска CLI с правильными путями
"""

import sys
import os

# Добавляем текущую директорию в путь
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from frameworks_and_drivers.cli import main

if __name__ == "__main__":
    main()
