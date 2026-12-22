#!/usr/bin/env python3
"""Emite evento real de fecha-portas para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("fecha-portas")
if __name__ == "__main__":
    print(emissor.emitir("porta perigosa aberta", ip="1.2.3.4"))
