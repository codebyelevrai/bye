# 🎯 Bye Language

**Bye** est un langage maître qui orchestre Python, Lua, JavaScript, HTML et CSS dans un seul fichier.

## 🚀 Concept

Bye ne remplace pas les langages existants, il les **coordonne**. Vous définissez des variables une seule fois, et tous les langages y ont accès.

```bye
let title = "Mon Site"
let x = 10

html {
    <h1>{title}</h1>
}

css {
    h1 { color: red; }
}

python {
    print(x * 2)  # 20
}

js {
    console.log(x + 5)  // 15
}

lua {
    print(x + 10)  -- 20
}
```

## 📐 Syntaxe

### Variables Bye

```bye
let name = "Alice"
let age = 25
let pi = 3.14
```

### Blocs de code

```bye
langage {
    code...
}
```

Langages supportés:
- `python` - Code Python
- `js` - Code JavaScript (Node.js)
- `lua` - Code Lua
- `html` - Génère output.html
- `css` - Génère style.css

### Interpolation

Dans HTML et CSS, utilisez `{variable}` pour injecter des variables:

```bye
let color = "blue"

html {
    <h1 style="color: {color}">Titre</h1>
}

css {
    body { background: {color}; }
}
```

## 🏗️ Architecture

```
bye/
├── main.py              # Point d'entrée
├── core/
│   ├── parser.py        # Parse les variables et blocs
│   ├── runtime.py       # Orchestre l'exécution
│   └── scope.py         # Gère les variables partagées
├── engines/
│   ├── python_engine.py # Moteur Python
│   ├── js_engine.py     # Moteur JavaScript
│   ├── lua_engine.py    # Moteur Lua
│   ├── html_engine.py   # Générateur HTML
│   └── css_engine.py    # Générateur CSS
└── examples/
    ├── demo.bye         # Démonstration complète
    ├── simple.bye       # Exemple simple
    └── calculator.bye   # Calculateur multi-langages
```

## 🎮 Installation

### Prérequis

- Python 3.7+
- Node.js (pour JavaScript)
- Lua (pour Lua)

### Ubuntu/Debian

```bash
sudo apt install python3 nodejs lua5.4
```

### macOS

```bash
brew install python node lua
```

## 🚀 Utilisation

```bash
python main.py fichier.bye
```

### Exemple simple

Créez `hello.bye`:

```bye
let name = "World"

python {
    print(f"Hello {name}!")
}

html {
    <h1>Hello {name}!</h1>
}
```

Exécutez:

```bash
python main.py hello.bye
```

Résultat:
- Affiche "Hello World!" dans le terminal
- Génère `output.html` avec le titre

## 📋 Exemples

### 1. Exemple simple

```bash
python main.py examples/simple.bye
```

### 2. Démonstration complète

```bash
python main.py examples/demo.bye
```

Génère:
- `output.html` - Page web avec interpolation
- `style.css` - Styles avec variables Bye
- Exécute Python, JS et Lua

### 3. Calculateur

```bash
python main.py examples/calculator.bye
```

## 🧠 Règles fondamentales

1. **Les variables viennent de Bye** - Définies une seule fois avec `let`
2. **Les blocs sont isolés** - Chaque langage s'exécute indépendamment
3. **Aucun langage ne décide seul** - Bye orchestre l'ordre d'exécution
4. **Bye contrôle, les langages exécutent** - Architecture maître-esclave

## 🔧 Comment ça marche

1. **Parsing** - Extraction des variables et blocs
2. **Scope** - Chargement des variables dans le scope partagé
3. **Exécution** - Chaque bloc reçoit les variables et s'exécute
4. **Génération** - HTML/CSS créent des fichiers

```
Fichier .bye
    ↓
Parser (variables + blocs)
    ↓
Scope (variables partagées)
    ↓
Moteurs (python, js, lua, html, css)
    ↓
Résultats (fichiers + sorties console)
```

## 🎨 Cas d'usage

### Site web dynamique

```bye
let siteName = "Mon Portfolio"
let theme = "#6c5ce7"

html {
    <!DOCTYPE html>
    <html>
    <head>
        <title>{siteName}</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <h1>{siteName}</h1>
        <p>Bienvenue sur mon site!</p>
    </body>
    </html>
}

css {
    body {
        background: {theme};
        color: white;
    }
}

python {
    print(f"Site généré: {siteName}")
}
```

### Analyse de données

```bye
let data = 100

python {
    import math
    result = math.sqrt(data)
    print(f"Racine carrée: {result}")
}

js {
    const doubled = data * 2;
    console.log(`Doublé: ${doubled}`);
}

html {
    <h1>Analyse de {data}</h1>
}
```

## 🔐 Sécurité

- Python s'exécute avec un environnement restreint (`__builtins__` limité)
- JavaScript et Lua s'exécutent dans des processus isolés
- Timeout de 5 secondes pour éviter les boucles infinies

## 🤝 Contribution

Bye est open source! Vous pouvez:
- Ajouter de nouveaux moteurs de langages
- Améliorer le parser
- Créer des exemples
- Optimiser les performances

## 📝 Licence

MIT License - Utilisez Bye librement dans vos projets!

## 🎯 Philosophie

> "Un langage pour les gouverner tous"

Bye n'est pas un remplaçant, c'est un **coordinateur**. Il permet aux langages de travailler ensemble, chacun faisant ce qu'il fait de mieux.

---

**Made with 💜 by the Bye community**
