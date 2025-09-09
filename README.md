# Safe Zip Bomb Demo

This repository contains a **safe, educational Python script** that demonstrates the principle of a zip bomb.  
Instead of creating a dangerous archive that expands into terabytes, this script generates a harmless 10 MB file filled with zeros, compresses it into a few KB, and then extracts it back.

## How It Works
1. Creates a 10 MB dummy file (`bigfile.txt`).
2. Compresses it into `smallbomb.zip` (a few KB).
3. Extracts the file back to show how a small `.zip` can expand dramatically.

## ⚠️ Disclaimer
This will not harm your system unless you tweak it.  
It is only meant for **learning and demonstration** purposes.

## Usage
```bash
python safe_zipbomb.py
