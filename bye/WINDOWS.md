# ⚡ Guide Rapide Windows - Bye Language

## 🚀 Utilisation Simple et Rapide

### Mode Normal (défaut)
```powershell
python main.py examples/simple.bye
```
**Sortie**: Affiche les résultats + fichiers générés

### Mode Silencieux (RAPIDE ⚡)
```powershell
python main.py -q examples/simple.bye
```
**Sortie**: Affiche uniquement les résultats Python/JS/Lua

### Mode Verbeux (détaillé)
```powershell
python main.py -v examples/demo.bye
```
**Sortie**: Affiche tous les détails d'exécution

## 📋 Exemples Rapides

```powershell
# Simple (HTML + CSS + Python)
python main.py -q examples/simple.bye

# Demo complet
python main.py -q examples/demo.bye

# Calculateur
python main.py -q examples/calculator.bye

# Web App
python main.py -q examples/webapp.bye
```

## 🎯 Ouvrir le résultat

```powershell
# Ouvrir le HTML généré
start output.html
```

## 💡 Créer un Script Batch Rapide

Créez `bye.bat`:
```batch
@echo off
python main.py -q %*
```

Puis utilisez simplement:
```powershell
.\bye examples/demo.bye
```

## 🔥 Mode Ultra-Rapide

Créez `bye-fast.bat`:
```batch
@echo off
python main.py -q %1 > nul 2>&1
start output.html
```

Puis:
```powershell
.\bye-fast examples/webapp.bye
```
**Résultat**: Génère et ouvre directement dans le navigateur!

## 📊 Comparaison des Modes

| Mode | Commande | Vitesse | Sortie |
|------|----------|---------|--------|
| Normal | `python main.py file.bye` | ⚡⚡ | Détails + résultats |
| Silencieux | `python main.py -q file.bye` | ⚡⚡⚡ | Résultats uniquement |
| Verbeux | `python main.py -v file.bye` | ⚡ | Tous les détails |

## 🎨 Exemple Complet

```powershell
# 1. Créer un fichier
notepad test.bye
```

Contenu:
```bye
let nom = "Test Rapide"

python {
    print(f"Génération de {nom}...")
}

html {
    <h1>{nom}</h1>
    <p>Généré en quelques millisecondes!</p>
}
```

```powershell
# 2. Exécuter en mode rapide
python main.py -q test.bye

# 3. Ouvrir
start output.html
```

**C'est tout! 🎉**

## 🔧 Alias PowerShell (optionnel)

Ajoutez dans votre profil PowerShell:
```powershell
function bye { python main.py -q $args }
function byev { python main.py -v $args }
```

Puis utilisez:
```powershell
bye examples/demo.bye
byev examples/showcase.bye
```

---

**Mode silencieux = Vitesse maximale! ⚡**
