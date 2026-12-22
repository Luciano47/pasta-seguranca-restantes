#!/usr/bin/env python3
"""Emite evento real de guardiao para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("guardiao")
if __name__ == "__main__":
    print(emissor.emitir("hash desconhecido arquivo alterado", ip="1.2.3.4"))
