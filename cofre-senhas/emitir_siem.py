#!/usr/bin/env python3
"""Emite evento real de cofre-senhas para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("cofre-senhas")
if __name__ == "__main__":
    print(emissor.emitir("login negado", ip="1.2.3.4"))
