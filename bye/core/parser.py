import re

def parse(code):
    """
    Parse le code Bye et extrait :
    - Les variables (let x = ...)
    - Les blocs de langage (python { ... })
    """
    
    # Extraire les variables Bye (let name = value)
    variables = {}
    var_pattern = r'let\s+(\w+)\s*=\s*(.+?)(?=\n|$)'
    
    for match in re.finditer(var_pattern, code):
        name = match.group(1)
        value = match.group(2).strip()
        
        # Évaluer la valeur (string, number, etc.)
        try:
            # Si c'est entre guillemets, c'est une string
            if (value.startswith('"') and value.endswith('"')) or \
               (value.startswith("'") and value.endswith("'")):
                variables[name] = value[1:-1]
            # Sinon essayer de l'évaluer comme nombre
            elif value.replace('.', '').replace('-', '').isdigit():
                variables[name] = float(value) if '.' in value else int(value)
            else:
                variables[name] = value
        except:
            variables[name] = value
    
    # Extraire les blocs de code (lang { ... })
    # On doit gérer les accolades imbriquées correctement
    # et ignorer les accolades dans les strings
    # IMPORTANT: Les blocs doivent être en début de ligne
    blocks = []
    
    # Trouver tous les débuts de blocs potentiels (début de ligne uniquement)
    i = 0
    while i < len(code):
        # Vérifier qu'on est en début de ligne
        if i == 0 or code[i-1] == '\n':
            # Chercher un mot suivi d'une accolade ouvrante
            match = re.match(r'(\w+)\s*\{', code[i:])
            if match:
                lang = match.group(1).lower()
                
                # Ignorer les blocs "let"
                if lang == 'let':
                    i += match.end()
                    continue
                
                # Trouver l'accolade fermante correspondante
                start = i + match.end()
                depth = 1
                j = start
                in_string = False
                string_char = None
                escaped = False
                
                while j < len(code) and depth > 0:
                    char = code[j]
                    
                    # Gestion des échappements
                    if escaped:
                        escaped = False
                        j += 1
                        continue
                    
                    if char == '\\':
                        escaped = True
                        j += 1
                        continue
                    
                    # Gestion des strings
                    if char in ('"', "'") and not in_string:
                        in_string = True
                        string_char = char
                    elif char == string_char and in_string:
                        in_string = False
                        string_char = None
                    # Compter les accolades seulement si on n'est pas dans une string
                    elif not in_string:
                        if char == '{':
                            depth += 1
                        elif char == '}':
                            depth -= 1
                    
                    j += 1
                
                if depth == 0:
                    block_code = code[start:j-1]
                    # Enlever seulement les newlines au début/fin, pas les espaces
                    block_code = block_code.strip('\n')
                    blocks.append((lang, block_code))
                    i = j
                    continue
        
        i += 1
    
    return variables, blocks


def interpolate(code, variables):
    """
    Remplace les {var} par leurs valeurs
    """
    for name, value in variables.items():
        code = code.replace('{' + name + '}', str(value))
    return code
