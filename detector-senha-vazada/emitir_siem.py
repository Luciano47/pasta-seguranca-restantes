#!/usr/bin/env python3
"""Emite evento real de detector-senha-vazada para a Mosca SIEM (2 linhas)."""
from mosca_emissor import Emissor
emissor = Emissor("detector-senha-vazada")
if __name__ == "__main__":
    print(emissor.emitir("senha vazada phishing", ip="1.2.3.4"))
