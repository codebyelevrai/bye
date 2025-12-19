# 📚 Tutoriel Complet - Bye Language

## Table des Matières
1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Concepts de Base](#concepts-de-base)
4. [Variables](#variables)
5. [Blocs de Code](#blocs-de-code)
6. [Interpolation](#interpolation)
7. [Exemples Pratiques](#exemples-pratiques)
8. [Patterns Avancés](#patterns-avancés)
9. [Bonnes Pratiques](#bonnes-pratiques)

---

## Introduction

### Qu'est-ce que Bye?

Bye est un **langage orchestrateur** qui permet de combiner Python, JavaScript, Lua, HTML et CSS dans un seul fichier `.bye`.

**Philosophie**: Un langage pour les coordonner tous, pas pour les remplacer.

### Pourquoi Bye?

✅ **Un seul fichier** pour tout votre projet  
✅ **Variables partagées** entre tous les langages  
✅ **Ordre d'exécution contrôlé** par Bye  
✅ **Isolation des blocs** pour la sécurité  
✅ **Simple et lisible** comme du pseudocode  

---

## Installation

### Prérequis

```bash
# Python 3.7+ (REQUIS)
python3 --version

# Node.js (optionnel, pour JavaScript)
node --version

# Lua (optionnel, pour Lua)
lua -v
```

### Installation des dépendances

**Ubuntu/Debian**
```bash
sudo apt update
sudo apt install python3 nodejs lua5.4
```

**macOS**
```bash
brew install python node lua
```

### Vérifier l'installation

```bash
./install.sh
```

---

## Concepts de Base

### Structure d'un fichier .bye

```bye
# 1. Définir les variables
let variable = valeur

# 2. Définir les blocs
langage {
    code...
}
```

### Règles Fondamentales

1. **Bye contrôle** → Les langages exécutent
2. **Variables globales** → Définies une fois, accessibles partout
3. **Blocs isolés** → Pas de communication directe entre blocs
4. **Ordre séquentiel** → Exécution dans l'ordre d'apparition

---

## Variables

### Syntaxe

```bye
let nom = valeur
```

### Types supportés

```bye
# Strings
let message = "Bonjour"
let nom = 'Alice'

# Numbers
let age = 25
let pi = 3.14159

# Les variables sont automatiquement typées
```

### Portée

**Toutes les variables sont globales** et accessibles dans tous les blocs:

```bye
let x = 10

python {
    print(x)  # 10
}

js {
    console.log(x);  // 10
}

lua {
    print(x)  -- 10
}
```

---

## Blocs de Code

### Python

```bye
python {
    # Code Python standard
    print("Hello from Python")
    
    # Les variables Bye sont disponibles
    result = x * 2
    print(f"Result: {result}")
    
    # Fonctions disponibles: print, len, range, str, int, float
}
```

### JavaScript

```bye
js {
    // Code JavaScript (Node.js)
    console.log("Hello from JavaScript");
    
    // Les variables Bye sont disponibles
    const result = x * 3;
    console.log(`Result: ${result}`);
}
```

### Lua

```bye
lua {
    -- Code Lua standard
    print("Hello from Lua")
    
    -- Les variables Bye sont disponibles
    result = x * 4
    print("Result: " .. result)
}
```

### HTML

```bye
html {
    <!DOCTYPE html>
    <html>
    <head>
        <title>Mon Site</title>
    </head>
    <body>
        <h1>Bienvenue</h1>
    </body>
    </html>
}
```

Génère: `output.html`

### CSS

```bye
css {
    body {
        font-family: Arial;
        background: #f0f0f0;
    }
    
    h1 {
        color: blue;
    }
}
```

Génère: `style.css`

---

## Interpolation

### Dans HTML

```bye
let titre = "Mon Site"
let couleur = "rouge"

html {
    <h1>{titre}</h1>
    <p style="color: {couleur}">Texte en {couleur}</p>
}
```

### Dans CSS

```bye
let primaryColor = "#6c5ce7"
let fontSize = 16

css {
    h1 {
        color: {primaryColor};
        font-size: {fontSize}px;
    }
}
```

### Limitations

⚠️ L'interpolation fonctionne **uniquement** dans HTML et CSS  
⚠️ Dans Python/JS/Lua, utilisez les variables directement

---

## Exemples Pratiques

### 1. Hello World

```bye
let name = "World"

python {
    print(f"Hello {name}!")
}
```

**Exécution:**
```bash
python3 main.py hello.bye
```

**Sortie:**
```
Hello World!
```

---

### 2. Page Web Simple

```bye
let siteName = "Mon Portfolio"
let theme = "dark"

html {
    <!DOCTYPE html>
    <html>
    <head>
        <title>{siteName}</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <h1>{siteName}</h1>
        <p>Thème: {theme}</p>
    </body>
    </html>
}

css {
    body {
        background: #1a1a1a;
        color: white;
        font-family: Arial;
    }
}
```

---

### 3. Calculatrice Multi-langages

```bye
let a = 10
let b = 5

python {
    print(f"Python: {a} + {b} = {a + b}")
    print(f"Python: {a} * {b} = {a * b}")
}

js {
    console.log(`JS: ${a} ** ${b} = ${Math.pow(a, b)}`);
}

lua {
    print("Lua: " .. a .. " / " .. b .. " = " .. (a / b))
}
```

---

### 4. Dashboard avec Stats

```bye
let appName = "Dashboard"
let totalUsers = 1250
let activeUsers = 890

python {
    percentage = (activeUsers / totalUsers) * 100
    print(f"📊 {appName}")
    print(f"   Total: {totalUsers} utilisateurs")
    print(f"   Actifs: {activeUsers} ({percentage:.1f}%)")
}

html {
    <!DOCTYPE html>
    <html>
    <head>
        <title>{appName}</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <h1>{appName}</h1>
        <div class="stats">
            <div class="stat">
                <h2>{totalUsers}</h2>
                <p>Total Users</p>
            </div>
            <div class="stat">
                <h2>{activeUsers}</h2>
                <p>Active Users</p>
            </div>
        </div>
    </body>
    </html>
}

css {
    body {
        font-family: Arial;
        background: #f0f0f0;
        padding: 40px;
    }
    
    .stats {
        display: flex;
        gap: 20px;
    }
    
    .stat {
        background: white;
        padding: 30px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
}
```

---

## Patterns Avancés

### Pattern 1: Configuration Centralisée

```bye
# Toutes les config en haut
let apiUrl = "https://api.example.com"
let debug = 1
let version = 2.1

python {
    if debug:
        print(f"🔍 Debug mode ON")
        print(f"   API: {apiUrl}")
        print(f"   Version: {version}")
}

js {
    if (debug) {
        console.log(`Fetching from ${apiUrl}`);
    }
}
```

### Pattern 2: Multi-étapes

```bye
let data = 100

python {
    # Étape 1: Traitement Python
    processed = data * 2
    print(f"Python processed: {processed}")
}

js {
    // Étape 2: Validation JS
    const validated = data > 0;
    console.log(`Validated: ${validated}`);
}

html {
    <!-- Étape 3: Affichage -->
    <h1>Résultat: {data}</h1>
}
```

### Pattern 3: Génération de Thème

```bye
let primaryColor = "#667eea"
let secondaryColor = "#764ba2"
let textColor = "#333"

css {
    :root {
        --primary: {primaryColor};
        --secondary: {secondaryColor};
        --text: {textColor};
    }
    
    body {
        color: var(--text);
    }
    
    .button-primary {
        background: var(--primary);
    }
    
    .button-secondary {
        background: var(--secondary);
    }
}
```

---

## Bonnes Pratiques

### ✅ DO

1. **Nommer les variables clairement**
   ```bye
   let userCount = 100  # ✅ Clair
   let uc = 100         # ❌ Flou
   ```

2. **Grouper les variables par thème**
   ```bye
   # Theme colors
   let primaryColor = "#667eea"
   let secondaryColor = "#764ba2"
   
   # App config
   let appName = "MyApp"
   let version = 1.0
   ```

3. **Commenter les blocs complexes**
   ```bye
   python {
       # Calcul des statistiques avancées
       # Utilise l'algorithme de moyenne pondérée
       ...
   }
   ```

4. **Utiliser l'interpolation dans HTML/CSS**
   ```bye
   html {
       <h1>{title}</h1>  # ✅ Interpolation
   }
   ```

### ❌ DON'T

1. **Ne pas réutiliser les noms de variables**
   ```bye
   let x = 10
   let x = 20  # ❌ Conflits possibles
   ```

2. **Ne pas mélanger logique et présentation**
   ```bye
   # ❌ Mauvais
   html {
       <script>
           // Logique complexe ici
       </script>
   }
   
   # ✅ Bon
   js {
       // Logique ici
   }
   html {
       <!-- Présentation ici -->
   }
   ```

3. **Ne pas oublier les extensions de fichiers**
   ```bash
   # ❌
   python main.py script
   
   # ✅
   python main.py script.bye
   ```

---

## Dépannage

### Problème: "Module not found"

**Solution:** Vérifiez que vous êtes dans le bon répertoire
```bash
cd chemin/vers/bye
python3 main.py examples/demo.bye
```

### Problème: "Node.js n'est pas installé"

**Solution:** Installez Node.js ou désactivez les blocs JS
```bash
sudo apt install nodejs  # Ubuntu
brew install node        # macOS
```

### Problème: "Unexpected indent"

**Solution:** Vérifiez l'indentation dans les blocs Python
```bye
python {
    # ✅ Toutes les lignes alignées
    print("Hello")
    print("World")
}
```

---

## Ressources

- 📖 [README.md](README.md) - Documentation complète
- 🚀 [QUICKSTART.md](QUICKSTART.md) - Démarrage rapide
- 💡 [examples/](examples/) - Exemples de code
- 🐛 Issues - Rapporter un bug

---

## Contributeurs

Bye Language est open source! Contributions bienvenues:
- Améliorer le parser
- Ajouter des moteurs de langages
- Créer des exemples
- Améliorer la documentation

---

**Happy Coding with Bye! 🎉**
