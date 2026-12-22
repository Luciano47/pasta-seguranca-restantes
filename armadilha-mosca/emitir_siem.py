#!/usr/bin/env python3
"""Emite evento real de armadilha-mosca para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("armadilha-mosca")
if __name__ == "__main__":
    print(emissor.emitir("scan armadilha acionada", ip="1.2.3.4"))
