from core.parser import interpolate
import os

def run(code, scope):
    """
    Génère un fichier CSS avec interpolation des variables Bye
    """
    
    # Créer le dossier output s'il n'existe pas
    os.makedirs("output", exist_ok=True)
    
    # Interpoler les variables {var} dans le CSS
    css_code = interpolate(code, scope.export())
    
    # Écrire dans output/style.css
    output_path = os.path.join("output", "style.css")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(css_code)
    
    return output_path
