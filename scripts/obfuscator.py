#!/usr/bin/env python3
import base64
import sys

def obfuscate(text):
    encoded = base64.b64encode(text.encode()).decode()
    return encoded[::-1]

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 obfuscator.py <text>")
        sys.exit(1)
    print(f"Obfuscated: {obfuscate(sys.argv[1])}")