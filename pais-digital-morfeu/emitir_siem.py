#!/usr/bin/env python3
"""Emite evento real de pais-digital-morfeu para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("pais-digital-morfeu")
if __name__ == "__main__":
    print(emissor.emitir("hash de ameaca recebido", ip="1.2.3.4"))
