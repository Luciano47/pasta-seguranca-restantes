#!/usr/bin/env python3
"""Emite evento real de mosca-linux para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("mosca-linux")
if __name__ == "__main__":
    print(emissor.emitir("processo suspeito hash desconhecido", ip="1.2.3.4"))
