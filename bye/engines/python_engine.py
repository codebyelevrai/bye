import textwrap
import os

def run(code, scope):
    """
    Exécute du code Python avec les variables Bye injectées
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Diviser en lignes et supprimer les lignes vides au début/fin
    lines = code.split('\n')
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    
    if not lines:
        return
    
    # Trouver l'indentation minimale (hors lignes vides)
    min_indent = float('inf')
    for line in lines:
        if line.strip():  # Ignorer les lignes vides
            indent = len(line) - len(line.lstrip())
            min_indent = min(min_indent, indent)
    
    # Supprimer l'indentation minimale de chaque ligne
    if min_indent < float('inf'):
        cleaned_lines = []
        for line in lines:
            if line.strip():
                cleaned_lines.append(line[min_indent:])
            else:
                cleaned_lines.append('')
        code = '\n'.join(cleaned_lines)
    else:
        code = '\n'.join(lines)
    
    # Sauvegarder le script dans output/
    script_path = os.path.join("output", "script.py")
    with open(script_path, "w", encoding="utf-8") as f:
        # Ajouter les variables au début du script
        for name, value in scope.export().items():
            if isinstance(value, str):
                f.write(f'{name} = "{value}"\n')
            else:
                f.write(f'{name} = {value}\n')
        f.write('\n')
        f.write(code)
    
    # Créer un environnement sécurisé
    env = {
        "__builtins__": {
            "print": print,
            "len": len,
            "range": range,
            "str": str,
            "int": int,
            "float": float,
            "list": list,
            "dict": dict,
            "sum": sum,
            "min": min,
            "max": max,
        }
    }
    
    # Injecter les variables Bye
    env.update(scope.export())
    
    # Exécuter le code
    exec(code, env, {})
    
    return script_path
