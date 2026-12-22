#!/usr/bin/env python3
"""Emite evento real de escudo-hospital para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("escudo-hospital")
if __name__ == "__main__":
    print(emissor.emitir("acesso negado tentativas", ip="1.2.3.4"))
