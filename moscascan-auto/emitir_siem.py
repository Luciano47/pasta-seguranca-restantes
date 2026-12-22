#!/usr/bin/env python3
"""Emite evento real de moscascan-auto para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("moscascan-auto")
if __name__ == "__main__":
    print(emissor.emitir("quarentena arquivo do carro", ip="1.2.3.4"))
