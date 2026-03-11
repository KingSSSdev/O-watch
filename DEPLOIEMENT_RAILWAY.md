# 🚆 Déploiement sur Railway

Railway est une excellente plateforme pour déployer des applications Django avec une base de données PostgreSQL persistante. Voici les étapes pour votre projet.

## 1. Créez un compte Railway
- Rendez-vous sur https://railway.app
- Inscrivez-vous (Google/GitHub). Vous obtiendrez 5$ de crédits gratuits.

## 2. Préparez votre code
Assurez-vous d'avoir les changements suivants déployés :
- `requirements.txt` contient `gunicorn`, `dj-database-url`, `psycopg2-binary`, `whitenoise`
- `settings.py` lit `DATABASE_URL` via dj_database_url
- `Procfile` à la racine : `web: gunicorn djangoproject.wsgi --log-file -`
- Git commit et push sur GitHub

```bash
cd "c:/Users/abouj/Mes_Projets_SIBLI/Site Web e-Commerce advanced/Back-end"
git add requirements.txt djangoproject/settings.py Procfile
git commit -m "Ready for Railway"
git push origin main
```

## 3. Déployer via Railway
1. Connectez Railway à votre dépôt GitHub
2. Cliquez sur **New Project** → **Deploy from GitHub**
3. Sélectionnez le repo (`Back-end` ou celui que vous avez créé)
4. Railway détecte Django automatiquement
5. Laissez les variables par défaut ; vous pouvez ajouter :
   - `SECRET_KEY` : une longue clé aléatoire
   - `DEBUG` : `False`

Railway créera une base PostgreSQL et configurera `DATABASE_URL`.

> **Important** : pour que les migrations et fichiers statiques soient traités automatiquement, ajoutez un fichier `railway.json` à la racine du projet :
>
> ```json
> {
>   "scripts": {
>     "postdeploy": "python manage.py migrate --noinput && python manage.py collectstatic --noinput"
>   }
> }
> ```
>
> et un `runtime.txt` contenant `python-3.13` pour forcer la version de Python.


## 4. Configurer les variables d'environnement
Dans le dashboard Railway, ajoutez :
- `SECRET_KEY` : votre clé secrète
- `DEBUG` : False

Ces valeurs sont automatiquement injectées dans les conteneurs.

## 5. Build & Migration
Railway exécutera :

```bash
pip install -r requirements.txt
gunicorn djangoproject.wsgi
# migration automatique via `postdeploy` script
```
> Si vous obtenez un **500 Server Error**, activez temporairement `DEBUG=True` dans votre variable d'environnement ou consultez les logs (`Logs` tab) pour voir la trace complète. Vérifiez également que les migrations se sont bien appliquées et que `python manage.py collectstatic` a créé le dossier `staticfiles`.
Si nécessaire, ajoutez un script `postdeploy` dans `railway.json` :
```json
{
  "scripts": {
    "postdeploy": "python manage.py migrate --noinput && python manage.py collectstatic --noinput"
  }
}
```

## 6. Domain & SSL
- Votre app est accessible sur `https://<project>.railway.app`
- Ajoutez un domaine personnalisé dans **Settings > Domains** (facultatif)

## 7. Surveiller et gérer
- Logs: `Logs` tab
- Variables: `Settings > Variables`
- Base: `Plugins > PostgreSQL` (voir les identifiants, tables)

## 8. Déploiements futurs
Chaque push sur la branche associée déclenche un nouveau déploiement.

## 9. Points importants
- Railway met automatiquement `DATABASE_URL` → pas de configurations manuelles
- N'utilisez pas SQLite en production, PostgreSQL est géré pour vous
- Conservez vos fichiers statiques via WhiteNoise ou utilisez un plugin S3 pour un stockage externe

Bonne route avec Railway! 🚆
