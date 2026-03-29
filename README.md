# Bot Discord - Sondages Oui/Non

Bot Discord en Python pour créer des sondages interactifs avec boutons de vote, exactement comme dans l'image fournie.

## 🎯 Fonctionnalités

- ✅ Création de sondages Oui/Non interactifs
- ✅ Boutons cliquables pour voter
- ✅ Mise à jour en temps réel des résultats
- ✅ Pourcentages automatiques
- ✅ Comptage des votes
- ✅ Design Discord moderne avec embeds
- ✅ Support des commandes slash (/)

## 📋 Prérequis

- Python 3.8 ou supérieur
- Un compte Discord
- Un bot Discord créé sur le Discord Developer Portal

## 🚀 Installation

### 1. Cloner ou télécharger les fichiers

Assurez-vous d'avoir les fichiers suivants :
- `discord_poll_bot.py`
- `requirements.txt`
- `.env.example`

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

Ou manuellement :
```bash
pip install discord.py python-dotenv
```

### 3. Créer votre bot Discord

1. Allez sur https://discord.com/developers/applications
2. Cliquez sur "New Application"
3. Donnez un nom à votre application
4. Allez dans l'onglet "Bot"
5. Cliquez sur "Add Bot"
6. Copiez le **TOKEN** (gardez-le secret !)

### 4. Activer les intents nécessaires

Dans la page Bot :
- ✅ Activez "MESSAGE CONTENT INTENT"
- ✅ Activez "SERVER MEMBERS INTENT" (optionnel)

### 5. Inviter le bot sur votre serveur

1. Allez dans l'onglet "OAuth2" > "URL Generator"
2. Cochez :
   - `bot`
   - `applications.commands`
3. Dans "Bot Permissions", cochez :
   - Send Messages
   - Embed Links
   - Use Slash Commands
   - Read Message History
4. Copiez l'URL générée et ouvrez-la dans votre navigateur
5. Sélectionnez votre serveur et autorisez le bot

### 6. Configurer le token

Ouvrez le fichier `discord_poll_bot.py` et remplacez :
```python
TOKEN = 'VOTRE_TOKEN_ICI'
```

Par votre vrai token Discord.

**Alternative (plus sécurisé)** : Utilisez un fichier .env
```bash
# Renommez .env.example en .env
cp .env.example .env

# Éditez .env et ajoutez votre token
DISCORD_TOKEN=votre_vrai_token_ici
```

Puis modifiez le code pour utiliser :
```python
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
```

## 🎮 Utilisation

### Démarrer le bot

```bash
python discord_poll_bot.py
```

Vous devriez voir :
```
✅ Bot connecté en tant que VotreBot#1234
ID: 123456789
------
✅ 1 commande(s) slash synchronisée(s)
```

### Créer un sondage

**Méthode 1 : Commande Slash (recommandé)**
```
/sondage question:Vous aimez Leak2FiveM
```

**Méthode 2 : Commande avec préfixe**
```
!poll Vous aimez Leak2FiveM
```

### Voter

Les utilisateurs cliquent simplement sur les boutons "Oui" ou "Non" :
- Un clic sur "Oui" = vote Oui
- Un clic sur "Non" = vote Non
- Re-cliquer sur le même bouton = retirer son vote
- Cliquer sur l'autre bouton = changer de vote

### Résultats

Les résultats se mettent à jour automatiquement :
- Nombre de votes par option
- Pourcentage pour chaque option
- Total des votes

## 📝 Personnalisation

### Changer les couleurs

Dans le code, modifiez :
```python
color=discord.Color.dark_gray()  # Changez par .blue(), .green(), .red(), etc.
```

### Ajouter plus d'options

Pour créer des sondages avec plus de 2 options, vous pouvez modifier la classe `PollView` et ajouter plus de boutons.

### Limiter la durée

Ajoutez un timeout au sondage :
```python
view = PollView(poll_id, question, timeout=3600)  # 1 heure
```

## 🐛 Dépannage

### Le bot ne se connecte pas
- Vérifiez que votre token est correct
- Vérifiez que les intents sont activés dans le Developer Portal

### Les commandes slash ne fonctionnent pas
- Attendez quelques minutes après l'invitation du bot
- Utilisez `!poll` en attendant la synchronisation

### Les boutons ne répondent pas
- Vérifiez que le bot a les permissions "Send Messages" et "Embed Links"

## 📜 Licence

Ce code est fourni à titre éducatif. Utilisez-le librement !

## 🆘 Support

Pour toute question ou problème, vérifiez :
- La documentation de discord.py : https://discordpy.readthedocs.io/
- Le Discord Developer Portal : https://discord.com/developers/docs
