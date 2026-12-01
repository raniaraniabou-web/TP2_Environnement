#!/bin/bash
echo "================================"
echo "ANALYSE DE LA QUALITE DE L'AIR"
echo "================================"
mkdir -p ../results
echo "Execution du programme Python..."
python3 exploration.py
echo "Verification des resultats :"
ls -la ../results
