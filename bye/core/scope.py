class Scope:
    """
    Gère les variables Bye qui sont partagées entre tous les langages
    """
    
    def __init__(self):
        self.vars = {}
    
    def set(self, name, value):
        """Définir une variable"""
        self.vars[name] = value
    
    def get(self, name):
        """Récupérer une variable"""
        return self.vars.get(name)
    
    def export(self):
        """Exporter toutes les variables sous forme de dictionnaire"""
        return dict(self.vars)
    
    def update(self, variables):
        """Mettre à jour le scope avec plusieurs variables"""
        self.vars.update(variables)
    
    def __repr__(self):
        return f"Scope({self.vars})"
