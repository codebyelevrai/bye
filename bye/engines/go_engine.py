import subprocess
import tempfile
import json
import os

def run(code, scope):
    """
    Exécute du code Go avec les variables Bye injectées
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Préparer les variables (Go nécessite une fonction main)
    vars_code = ""
    for name, value in scope.export().items():
        if isinstance(value, str):
            vars_code += f'\t{name} := "{value}"\n'
        elif isinstance(value, bool):
            vars_code += f'\t{name} := {str(value).lower()}\n'
        else:
            vars_code += f'\t{name} := {value}\n'
    
    # Créer le code Go complet
    go_code = f"""package main

import (
\t"fmt"
\t"math"
)

func main() {{
{vars_code}

{code}
}}
"""
    
    # Sauvegarder le script dans output/
    script_path = os.path.join("output", "script.go")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(go_code)
    
    # Écrire dans un fichier temporaire et exécuter
    with tempfile.NamedTemporaryFile("w", suffix=".go", delete=False, encoding="utf-8") as f:
        f.write(go_code)
        temp_path = f.name
    
    try:
        result = subprocess.run(
            ["go", "run", temp_path],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.stdout:
            print(result.stdout, end='')
        if result.stderr:
            print(result.stderr, end='')
            
    except FileNotFoundError:
        print("⚠️  Go n'est pas installé. Installez-le pour exécuter du Go.")
        print("   💡 https://go.dev/doc/install")
    except subprocess.TimeoutExpired:
        print("⚠️  Timeout: le code Go a pris trop de temps")
    finally:
        os.unlink(temp_path)
    
    return script_path
