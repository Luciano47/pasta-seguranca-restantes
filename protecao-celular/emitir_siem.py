#!/usr/bin/env python3
"""Emite evento real de protecao-celular para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("protecao-celular")
if __name__ == "__main__":
    print(emissor.emitir("app suspeito bloqueado", ip="1.2.3.4"))
