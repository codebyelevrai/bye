from core.scope import Scope
from core.parser import parse

class Runtime:
    """
    Le runtime Bye orchestre l'exécution des blocs de code
    """
    
    def __init__(self, verbose=True):
        self.scope = Scope()
        self.engines = {}
        self.output_files = []
        self.verbose = verbose
    
    def register_engine(self, name, engine):
        """Enregistrer un moteur de langage"""
        self.engines[name] = engine
    
    def execute(self, code):
        """
        Exécuter le code Bye :
        1. Parser les variables et blocs
        2. Charger les variables dans le scope
        3. Exécuter chaque bloc dans l'ordre
        """
        
        # Parser le code
        variables, blocks = parse(code)
        
        # Charger les variables dans le scope
        self.scope.update(variables)
        
        if self.verbose:
            print(f"🚀 Bye Runtime démarré")
            print(f"📦 Variables: {self.scope.export()}")
            print(f"📋 {len(blocks)} blocs détectés\n")
        
        # Exécuter chaque bloc
        for lang, block_code in blocks:
            if lang in self.engines:
                if self.verbose:
                    print(f"▶️  Exécution du bloc [{lang}]")
                try:
                    result = self.engines[lang].run(block_code, self.scope)
                    if result:
                        self.output_files.append(result)
                    if self.verbose:
                        print(f"✅ Bloc [{lang}] terminé\n")
                except Exception as e:
                    print(f"❌ Erreur dans le bloc [{lang}]: {e}\n")
            else:
                if self.verbose:
                    print(f"⚠️  Moteur non trouvé pour: {lang}\n")
        
        # Afficher les fichiers générés
        if self.verbose and self.output_files:
            print(f"📁 Fichiers générés:")
            for file in self.output_files:
                print(f"   - {file}")
        
        return self.output_files
