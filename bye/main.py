#!/usr/bin/env python3
"""
Bye Language Interpreter
Un langage maître qui orchestre Python, Lua, JavaScript, HTML et CSS
"""

import sys
from pathlib import Path

# Ajouter le répertoire courant au path
sys.path.insert(0, str(Path(__file__).parent))

from core.runtime import Runtime
from engines import python_engine, lua_engine, js_engine, html_engine, css_engine
from engines import ruby_engine, php_engine, go_engine, rust_engine


def main():
    """
    Point d'entrée principal de l'interpréteur Bye
    """
    
    # Parser les arguments
    verbose = '--verbose' in sys.argv or '-v' in sys.argv
    quiet = '--quiet' in sys.argv or '-q' in sys.argv
    
    # Filtrer les flags des arguments
    args = [arg for arg in sys.argv[1:] if not arg.startswith('-')]
    
    # Vérifier les arguments
    if len(args) < 1:
        print("Usage: python main.py [OPTIONS] <fichier.bye>")
        print("\nOptions:")
        print("  -v, --verbose    Mode verbeux (affiche tous les détails)")
        print("  -q, --quiet      Mode silencieux (affiche seulement les erreurs)")
        print("\nExemple:")
        print("  python main.py examples/demo.bye")
        print("  python main.py -q examples/simple.bye")
        sys.exit(1)
    
    # Récupérer le chemin du fichier
    file_path = args[0]
    
    # Vérifier que le fichier existe
    if not Path(file_path).exists():
        print(f"❌ Erreur: le fichier '{file_path}' n'existe pas")
        sys.exit(1)
    
    # Vérifier l'extension
    if not file_path.endswith('.bye'):
        print(f"⚠️  Attention: le fichier ne se termine pas par .bye")
    
    # Lire le code
    with open(file_path, 'r', encoding='utf-8') as f:
        code = f.read()
    
    # Créer le runtime (verbose par défaut, sauf si --quiet)
    show_verbose = (not quiet) if not verbose else verbose
    runtime = Runtime(verbose=show_verbose)
    
    # Enregistrer tous les moteurs
    runtime.register_engine('python', python_engine)
    runtime.register_engine('lua', lua_engine)
    runtime.register_engine('js', js_engine)
    runtime.register_engine('html', html_engine)
    runtime.register_engine('css', css_engine)
    runtime.register_engine('ruby', ruby_engine)
    runtime.register_engine('php', php_engine)
    runtime.register_engine('go', go_engine)
    runtime.register_engine('rust', rust_engine)
    
    if show_verbose:
        print("=" * 60)
        print("🎯 BYE LANGUAGE INTERPRETER")
        print("=" * 60)
        print(f"📄 Fichier: {file_path}\n")
    
    # Exécuter le code
    try:
        files = runtime.execute(code)
        if show_verbose:
            print("\n" + "=" * 60)
            print("✅ Exécution terminée avec succès!")
            print("=" * 60)
        elif not quiet and files:
            print(f"✅ Générés: {', '.join(files)}")
    except Exception as e:
        print(f"\n❌ Erreur fatale: {e}")
        if verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
