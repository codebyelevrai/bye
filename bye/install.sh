#!/bin/bash

# Script d'installation pour Bye Language

echo "🎯 Installation de Bye Language"
echo "================================"
echo ""

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    echo "   Ubuntu/Debian: sudo apt install python3"
    echo "   macOS: brew install python3"
    exit 1
fi
echo "✅ Python 3 détecté"

# Vérifier Node.js (optionnel)
if command -v node &> /dev/null; then
    echo "✅ Node.js détecté (JavaScript activé)"
else
    echo "⚠️  Node.js non trouvé (JavaScript désactivé)"
    echo "   Ubuntu/Debian: sudo apt install nodejs"
    echo "   macOS: brew install node"
fi

# Vérifier Lua (optionnel)
if command -v lua &> /dev/null; then
    echo "✅ Lua détecté (Lua activé)"
else
    echo "⚠️  Lua non trouvé (Lua désactivé)"
    echo "   Ubuntu/Debian: sudo apt install lua5.4"
    echo "   macOS: brew install lua"
fi

echo ""
echo "================================"
echo "✅ Installation terminée!"
echo ""
echo "Pour tester Bye:"
echo "  python3 main.py examples/demo.bye"
echo ""
