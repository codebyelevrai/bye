import subprocess
import tempfile
import json
import os

def run(code, scope):
    """
    Exécute du code PHP avec les variables Bye injectées
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Préparer les variables
    vars_code = "<?php\n"
    for name, value in scope.export().items():
        if isinstance(value, str):
            vars_code += f'${name} = "{value}";\n'
        elif isinstance(value, bool):
            vars_code += f'${name} = {str(value).lower()};\n'
        else:
            vars_code += f'${name} = {value};\n'
    
    # Créer le code PHP complet
    php_code = f"""
{vars_code}

{code}
?>
"""
    
    # Sauvegarder le script dans output/
    script_path = os.path.join("output", "script.php")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(php_code)
    
    # Écrire dans un fichier temporaire et exécuter
    with tempfile.NamedTemporaryFile("w", suffix=".php", delete=False, encoding="utf-8") as f:
        f.write(php_code)
        temp_path = f.name
    
    try:
        result = subprocess.run(
            ["php", temp_path],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.stdout:
            print(result.stdout, end='')
        if result.stderr:
            print(result.stderr, end='')
            
    except FileNotFoundError:
        print("⚠️  PHP n'est pas installé. Installez-le pour exécuter du PHP.")
        print("   💡 Windows: https://windows.php.net/download/")
        print("   💡 Linux: sudo apt install php")
    except subprocess.TimeoutExpired:
        print("⚠️  Timeout: le code PHP a pris trop de temps")
    finally:
        os.unlink(temp_path)
    
    return script_path
