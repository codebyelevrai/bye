import subprocess
import tempfile
import json
import os

def run(code, scope):
    """
    Exécute du code Lua avec les variables Bye injectées
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Préparer les variables avec local
    vars_code = ""
    for name, value in scope.export().items():
        if isinstance(value, str):
            vars_code += f'local {name} = "{value}"\n'
        else:
            vars_code += f'local {name} = {value}\n'
    
    # Créer le code Lua complet
    lua_code = f"""
{vars_code}

{code}
"""
    
    # Sauvegarder le script dans output/
    script_path = os.path.join("output", "script.lua")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(lua_code)
    
    # Écrire dans un fichier temporaire et exécuter
    with tempfile.NamedTemporaryFile("w", suffix=".lua", delete=False) as f:
        f.write(lua_code)
        temp_path = f.name
    
    try:
        result = subprocess.run(
            ["lua", temp_path],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.stdout:
            print(result.stdout, end='')
        if result.stderr:
            print(result.stderr, end='')
            
    except FileNotFoundError:
        print("⚠️  Lua n'est pas installé. Installez-le pour exécuter du Lua.")
    except subprocess.TimeoutExpired:
        print("⚠️  Timeout: le code Lua a pris trop de temps")
    finally:
        os.unlink(temp_path)
    
    return script_path