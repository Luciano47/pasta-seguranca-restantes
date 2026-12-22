#!/usr/bin/env python3
"""Emite evento real de escudo-iot para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("escudo-iot")
if __name__ == "__main__":
    print(emissor.emitir("aparelho desconhecido bloqueado", ip="1.2.3.4"))
