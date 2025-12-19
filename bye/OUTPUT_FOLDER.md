# 📁 Dossier Output - Organisation des Fichiers

## 🎯 Structure

Tous les fichiers générés par Bye sont maintenant organisés dans le dossier `output/`:

```
bye/
├── main.py
├── examples/
└── output/              ← Tous les fichiers générés ici
    ├── index.html       ← Page web générée
    ├── style.css        ← Styles CSS
    ├── script.py        ← Code Python sauvegardé
    ├── script.js        ← Code JavaScript sauvegardé
    └── script.lua       ← Code Lua sauvegardé
```

## ✅ Avantages

✅ **Organisation claire** - Tous les fichiers au même endroit
✅ **Pas de pollution** - Le dossier racine reste propre
✅ **Facile à partager** - Copiez juste le dossier `output/`
✅ **Facile à nettoyer** - Supprimez juste le dossier `output/`

## 📋 Fichiers Générés

### HTML - `output/index.html`
Le fichier HTML principal avec structure complète automatique.

### CSS - `output/style.css`
Les styles CSS avec interpolation des variables.

### Python - `output/script.py`
Le code Python avec les variables injectées au début.

### JavaScript - `output/script.js`
Le code JavaScript avec les variables injectées.

### Lua - `output/script.lua`
Le code Lua avec les variables injectées.

## 🚀 Utilisation

```powershell
# Générer les fichiers
python main.py -q examples/demo.bye

# Ouvrir le résultat
start output\index.html

# Ou avec le lanceur rapide
.\bye-fast examples/demo.bye
```

## 📂 Exemple Complet

**Fichier: `test.bye`**
```bye
let titre = "Mon App"
let nom = "Bob"

python {
    print(f"Hello {nom}!")
}

html {
    <h1>App de {nom}</h1>
}

css {
    h1 { color: blue; }
}
```

**Résultat après `python main.py test.bye`:**
```
output/
├── index.html       ← HTML complet avec titre "Mon App"
├── style.css        ← h1 { color: blue; }
└── script.py        ← print(f"Hello Bob!")
```

## 🧹 Nettoyer les Fichiers

```powershell
# Windows
rmdir /s /q output

# Linux/Mac
rm -rf output
```

Le dossier sera automatiquement recréé à la prochaine exécution.

## 🎨 Structure HTML Générée

Le `index.html` a automatiquement le lien vers `style.css`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Mon App</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>App de Bob</h1>
</body>
</html>
```

**Les chemins sont relatifs, tout fonctionne automatiquement!** ✨

---

**Organisation = Clarté = Productivité! 🚀**
