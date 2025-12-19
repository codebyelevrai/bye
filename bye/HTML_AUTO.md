# ✨ Nouvelle Fonctionnalité - HTML Auto-Structure

## 🎯 Structure HTML Automatique

Bye génère maintenant automatiquement la structure HTML complète! 

### Avant (vous deviez tout écrire)
```bye
html {
    <!DOCTYPE html>
    <html>
    <head>
        <title>Mon Site</title>
        <link rel="stylesheet" href="style.css">
    </head>
    <body>
        <h1>Mon contenu</h1>
    </body>
    </html>
}
```

### Maintenant (écrivez juste le contenu!)
```bye
let titre = "Mon Site"

html {
    <h1>Mon contenu</h1>
    <p>Simple et rapide!</p>
}
```

## ✅ Ce qui est ajouté automatiquement

- `<!DOCTYPE html>`
- `<html lang="en">`
- `<head>` avec charset UTF-8
- Viewport meta tag (responsive)
- `<title>` (utilise la variable `titre` ou `title` si disponible)
- **Lien automatique vers `style.css`**
- `<body>` qui entoure votre contenu

## 🎨 Exemple complet

```bye
let titre = "Portfolio"
let nom = "Alice"

html {
    <h1>Bienvenue sur le portfolio de {nom}</h1>
    <p>Découvrez mes projets</p>
}

css {
    body {
        font-family: Arial;
        background: linear-gradient(to right, purple, blue);
        color: white;
        padding: 40px;
    }
}
```

**Résultat**: Fichier HTML complet avec structure + style CSS automatiquement lié!

## 🔧 Mode avancé

Si vous voulez contrôler totalement la structure, écrivez le `<!DOCTYPE html>` vous-même et Bye n'ajoutera rien:

```bye
html {
    <!DOCTYPE html>
    <html>
    <head>
        <!-- Votre structure personnalisée -->
    </head>
    <body>
        <!-- Votre contenu -->
    </body>
    </html>
}
```

## 📝 Variable de titre

Le titre de la page utilise automatiquement:
1. La variable `titre` (prioritaire)
2. La variable `title` 
3. "Document" par défaut

```bye
let titre = "Ma Super Page"

html {
    <h1>Contenu</h1>
}
```
→ `<title>Ma Super Page</title>`

---

**Plus simple, plus rapide, plus puissant! ⚡**
