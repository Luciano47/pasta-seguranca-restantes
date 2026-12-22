#!/usr/bin/env python3
"""Emite evento real de escudo-energia para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("escudo-energia")
if __name__ == "__main__":
    print(emissor.emitir("comando perigoso bloqueado", ip="1.2.3.4"))
