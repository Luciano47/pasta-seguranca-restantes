#!/usr/bin/env python3
"""Emite evento real de mosca-firewall para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("mosca-firewall")
if __name__ == "__main__":
    print(emissor.emitir("bloqueio porta perigosa", ip="1.2.3.4"))
