#!/usr/bin/env python3
"""Emite evento real de morfeu para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("morfeu")
if __name__ == "__main__":
    print(emissor.emitir("estranho bloqueado sem responsavel", ip="1.2.3.4"))
