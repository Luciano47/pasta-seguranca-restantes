#!/usr/bin/env python3
"""Emite evento real de vapor-barato para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("vapor-barato")
if __name__ == "__main__":
    print(emissor.emitir("comando nao autorizado bloqueado", ip="1.2.3.4"))
