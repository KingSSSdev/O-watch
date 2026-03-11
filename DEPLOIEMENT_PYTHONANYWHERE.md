# 📋 Guide Déploiement PythonAnywhere

## Étape 1: Créer un compte
1. Allez sur https://www.pythonanywhere.com
2. Créez un compte gratuit (username = votre nom de domaine)

## Étape 2: Pousser votre code sur GitHub
```bash
cd "c:\Users\abouj\Mes_Projets_SIBLI\Site Web e-Commerce advanced\Back-end"
git init
git add .
git commit -m "Déploiement initial"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/montres-shop.git
git push -u origin main
```

## Étape 3: Sur PythonAnywhere - Configuration Web
1. Allez dans **Web** → **Add a new web app**
2. Choisissez **Manual configuration** → **Python 3.10**
3. Dans **Code** section, mettez le chemin:
   ```
   /home/votreusername/Back-end
   ```

## Étape 4: Sur PythonAnywhere - Clone le repo
Ouvrez **Bash console**:
```bash
git clone https://github.com/VOTRE_USERNAME/montres-shop.git
mv montres-shop Back-end
cd Back-end
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

## Étape 5: Configuration WSGI
1. Allez dans **Web** → cliquez sur votre app
2. Éditez le fichier WSGI (`/home/username/Back-end/djangoproject/wsgi.py`)
3. Remplacez le contenu par:

```python
import os
import sys
path = '/home/votreusername/Back-end'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'djangoproject.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## Étape 6: Variables d'environnement
1. Dans **Web** → **Advanced** → **Environment variables**
2. Ajoutez:
   ```
   DEBUG=False
   SECRET_KEY=votre_clé_secrète_longue_et_aléatoire
   ```

## Étape 7: Recharger l'app
1. Allez dans **Web**
2. Cliquez sur le bouton vert **Reload**

## ✅ C'est fait!
Votre site est accessible à: `https://votreusername.pythonanywhere.com`

## 📚 Notes importantes:
- PythonAnywhere utilise **SQLite par défaut** ✓
- Les fichiers **STATIC** et **MEDIA** sont configurés ✓
- DEBUG est désactivé en production ✓
- Chaque modification du code: `git push` → **Reload** l'app

## 🔧 En cas de problème:
- Consultez les **Error logs** dans **Web** tab
- Vérifiez le **Server log** pour les erreurs
