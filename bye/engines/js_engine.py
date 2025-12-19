import subprocess
import tempfile
import json
import os

def run(code, scope):
    """
    Exécute du code JavaScript avec les variables Bye injectées
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Préparer les variables
    data = json.dumps(scope.export())
    
    # Créer le code JS complet avec injection des variables
    js_code = f"""
const vars = {data};
Object.assign(globalThis, vars);

{code}
"""
    
    # Sauvegarder le script dans output/
    script_path = os.path.join("output", "script.js")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(js_code)
    
    # Écrire dans un fichier temporaire et exécuter
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js_code)
        temp_path = f.name
    
    try:
        result = subprocess.run(
            ["node", temp_path],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.stdout:
            print(result.stdout, end='')
        if result.stderr:
            print(result.stderr, end='')
            
    except FileNotFoundError:
        print("⚠️  Node.js n'est pas installé. Installez-le pour exécuter du JavaScript.")
    except subprocess.TimeoutExpired:
        print("⚠️  Timeout: le code JavaScript a pris trop de temps")
    finally:
        os.unlink(temp_path)
    
    return script_path
