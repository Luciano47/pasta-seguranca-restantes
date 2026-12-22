#!/usr/bin/env python3
"""Emite evento real de escudo-anti-hacker para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("escudo-anti-hacker")
if __name__ == "__main__":
    print(emissor.emitir("scan brute login falhou", ip="1.2.3.4"))
