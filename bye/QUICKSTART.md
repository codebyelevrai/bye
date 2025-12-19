# 🚀 Guide de Démarrage Rapide - Bye Language

## Installation

### Prérequis
- Python 3.7+ (requis)
- Node.js (optionnel, pour JavaScript)
- Lua (optionnel, pour Lua)

### Vérification
```bash
./install.sh
```

## Premier Programme

### 1. Créer un fichier `hello.bye`

```bye
let name = "World"

python {
    print(f"Hello {name} from Python!")
}

html {
    <h1>Hello {name}!</h1>
}
```

### 2. Exécuter

```bash
python3 main.py hello.bye
```

## Syntaxe de Base

### Variables
```bye
let message = "Bonjour"
let count = 42
let pi = 3.14
```

### Blocs de Code

**Python**
```bye
python {
    print(f"Message: {message}")
    result = count * 2
    print(f"Double: {result}")
}
```

**JavaScript**
```bye
js {
    console.log(`Count: ${count}`);
    console.log(`Triple: ${count * 3}`);
}
```

**Lua**
```bye
lua {
    print("Count: " .. count)
    print("Quadruple: " .. (count * 4))
}
```

**HTML + CSS**
```bye
html {
    <!DOCTYPE html>
    <html>
    <head>
        <title>{message}</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <h1>{message}</h1>
        <p>Count: {count}</p>
    </body>
    </html>
}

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

## Interpolation

Dans HTML et CSS, utilisez `{variable}` :

```bye
let color = "red"
let size = 20

css {
    h1 {
        color: {color};
        font-size: {size}px;
    }
}
```

## Exemples Fournis

### Demo complet
```bash
python3 main.py examples/demo.bye
```
Génère une page web complète avec tous les langages.

### Simple
```bash
python3 main.py examples/simple.bye
```
Exemple minimaliste.

### Calculateur
```bash
python3 main.py examples/calculator.bye
```
Calculs multi-langages.

## Ordre d'Exécution

Bye exécute les blocs **dans l'ordre d'apparition** :

```bye
python {
    print("1. Python s'exécute en premier")
}

js {
    console.log("2. Puis JavaScript")
}

html {
    <!-- 3. Enfin HTML est généré -->
}
```

## Règles Importantes

1. ✅ **Les variables sont globales** - Définies une fois, accessibles partout
2. ✅ **Les blocs sont isolés** - Pas de communication inter-blocs
3. ✅ **Bye orchestre** - C'est Bye qui décide de l'ordre
4. ✅ **Interpolation automatique** - `{var}` dans HTML/CSS

## Fichiers Générés

- `output.html` - Généré par le bloc `html`
- `style.css` - Généré par le bloc `css`

## Dépannage

### "Node.js n'est pas installé"
```bash
# Ubuntu/Debian
sudo apt install nodejs

# macOS
brew install node
```

### "Lua n'est pas installé"
```bash
# Ubuntu/Debian
sudo apt install lua5.4

# macOS
brew install lua
```

### Erreur d'indentation Python
Assurez-vous que toutes les lignes dans le bloc Python ont la même indentation de base.

## Aller Plus Loin

- Lisez le [README.md](README.md) complet
- Explorez les exemples dans `examples/`
- Créez vos propres fichiers `.bye`

## Support

Pour signaler un bug ou suggérer une amélioration, créez une issue sur le dépôt GitHub.

---

**Amusez-vous bien avec Bye! 🎉**
