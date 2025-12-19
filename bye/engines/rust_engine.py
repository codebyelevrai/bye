import subprocess
import tempfile
import json
import os

def run(code, scope):
    """
    Exécute du code Rust avec les variables Bye injectées
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Préparer les variables
    vars_code = ""
    for name, value in scope.export().items():
        if isinstance(value, str):
            vars_code += f'\tlet {name} = "{value}";\n'
        elif isinstance(value, bool):
            vars_code += f'\tlet {name} = {str(value).lower()};\n'
        elif isinstance(value, int):
            vars_code += f'\tlet {name} = {value};\n'
        elif isinstance(value, float):
            vars_code += f'\tlet {name} = {value};\n'
    
    # Créer le code Rust complet
    rust_code = f"""fn main() {{
{vars_code}

{code}
}}
"""
    
    # Sauvegarder le script dans output/
    script_path = os.path.join("output", "script.rs")
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(rust_code)
    
    # Écrire dans un fichier temporaire et exécuter
    with tempfile.NamedTemporaryFile("w", suffix=".rs", delete=False, encoding="utf-8") as f:
        f.write(rust_code)
        temp_path = f.name
    
    try:
        # Compiler puis exécuter
        compile_result = subprocess.run(
            ["rustc", temp_path, "-o", temp_path + ".exe"],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if compile_result.returncode == 0:
            # Exécuter le binaire
            result = subprocess.run(
                [temp_path + ".exe"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.stdout:
                print(result.stdout, end='')
            if result.stderr:
                print(result.stderr, end='')
            
            # Nettoyer le binaire
            try:
                os.unlink(temp_path + ".exe")
            except:
                pass
        else:
            print("⚠️  Erreur de compilation Rust:")
            print(compile_result.stderr)
            
    except FileNotFoundError:
        print("⚠️  Rust n'est pas installé. Installez-le pour exécuter du Rust.")
        print("   💡 https://www.rust-lang.org/tools/install")
    except subprocess.TimeoutExpired:
        print("⚠️  Timeout: le code Rust a pris trop de temps")
    finally:
        try:
            os.unlink(temp_path)
        except:
            pass
    
    return script_path
