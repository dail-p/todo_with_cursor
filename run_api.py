#!/usr/bin/env python3
"""
API Runner

Скрипт для запуска HTTP API с правильными путями
"""

import sys
import os

# Добавляем текущую директорию в путь
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from frameworks_and_drivers.api import main

if __name__ == "__main__":
    main()
