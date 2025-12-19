from core.parser import interpolate
import os

def run(code, scope):
    """
    Génère un fichier HTML avec interpolation des variables Bye
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Interpoler les variables {var} dans le HTML
    html_code = interpolate(code, scope.export())
    
    # Vérifier si le code contient déjà une structure HTML complète
    has_doctype = '<!DOCTYPE' in html_code.upper()
    has_html_tag = '<html' in html_code.lower()
    
    # Si pas de structure complète, ajouter le template
    if not has_doctype or not has_html_tag:
        # Récupérer le titre depuis les variables Bye (si disponible)
        title = scope.get('title') or scope.get('titre') or 'Document'
        
        html_code = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
{html_code}
</body>
</html>"""
    
    # Écrire dans output/output.html
    output_path = os.path.join("output", "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_code)
    
    return output_path
