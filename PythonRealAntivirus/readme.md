# Real Antivirus - LA2 Project

## Overview
A simple antivirus prototype for Windows implemented in Python. It uses MD5 signature matching and basic heuristics to flag suspicious files. Infected files can be moved to a quarantine folder.

## Files
- antivirus.py - main program (Tkinter GUI + scanner)
- signatures.json - list of known-malware MD5 hashes (sample)
- quarantine/ - folder where quarantined files are moved
- logs/ - scan logs
- reports/ - scan reports

## Requirements
- Python 3.8 
- Run on Windows (GUI uses os.startfile)

## How to run
1. Place antivirus.py and signatures.json in the same directory.
2. (Optional) Add more MD5 signatures to signatures.json.
3. Run:
   ```bash
   python antivirus.py