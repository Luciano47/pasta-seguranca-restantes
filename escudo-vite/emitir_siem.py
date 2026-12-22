#!/usr/bin/env python3
"""Emite evento real de escudo-vite para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("escudo-vite")
if __name__ == "__main__":
    print(emissor.emitir("malware backdoor detectado", ip="1.2.3.4"))
