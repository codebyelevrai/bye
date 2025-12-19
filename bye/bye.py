#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.parser import parse_file
from core.scope import Scope
from core.runtime import Runtime
from engines import python_engine, lua_engine, js_engine, html_engine, css_engine

def main():
    if len(sys.argv) < 2:
        print("Usage: python bye.py fichier.bye")
        sys.exit(1)
    
    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"❌ Fichier introuvable: {filepath}")
        sys.exit(1)
    
    print(f"🚀 Exécution de {filepath}\n")
    print("=" * 50)
    
    try:
        blocks, variables = parse_file(filepath)
        scope = Scope()
        scope.update(variables)
        
        if variables:
            print(f"📦 Variables Bye: {variables}\n")
        
        runtime = Runtime(scope)
        runtime.register_engine('python', python_engine)
        runtime.register_engine('lua', lua_engine)
        runtime.register_engine('js', js_engine)
        runtime.register_engine('html', html_engine)
        runtime.register_engine('css', css_engine)
        
        for lang, code in blocks:
            print(f"\n▶️  Exécution bloc {lang.upper()}")
            print("-" * 50)
            runtime.execute(lang, code)
        
        print("\n" + "=" * 50)
        print("✅ Exécution terminée avec succès!")
        
    except Exception as e:
        print(f"\n❌ Erreur d'exécution: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
