#!/usr/bin/env python3
"""Emite evento real de fortaleza para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("fortaleza")
if __name__ == "__main__":
    print(emissor.emitir("acesso negado chave errada", ip="1.2.3.4"))
