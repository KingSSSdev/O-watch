# 📋 Guide Déploiement Vercel

## ⚠️ ATTENTION: Vercel + Django = Complexe

**Vercel n'est PAS optimisé pour Django!**
- Serverless functions ont des limitations
- Base de données SQLite en mémoire = données perdues
- Performance limitée pour les apps Django complexes

**Recommandation:** Utilisez **PythonAnywhere** ou **Railway** pour Django.

## Si vous insistez pour Vercel:

## Étape 1: Installer Vercel CLI
```bash
npm install -g vercel
```

## Étape 2: Pousser sur GitHub
```bash
cd "c:\Users\abouj\Mes_Projets_SIBLI\Site Web e-Commerce advanced\Back-end"
git add .
git commit -m "Vercel deployment"
git push origin main
```

## Étape 3: Déployer sur Vercel
```bash
vercel --prod
```

## Étape 4: Configuration
1. Dans le dashboard Vercel, allez dans **Settings** → **Environment Variables**
2. Ajoutez:
   ```
   SECRET_KEY=votre_clé_secrète_longue_et_aléatoire
   ```

## ✅ Résultat:
- Site accessible sur `https://votredomaine.vercel.app`
- MAIS: Base de données se vide à chaque redémarrage!

## 🔴 PROBLÈMES MAJEURS:
- **Données perdues** à chaque déploiement
- **Timeouts** pour les requêtes longues
- **Limites** de stockage et mémoire
- **Pas adapté** aux apps e-commerce avec paniers

## 💡 MEILLEURE ALTERNATIVE:
**Railway.app** (gratuit avec $5 crédits/mois)
- Support Django natif
- Base de données PostgreSQL persistante
- Déploiement simple
- Performance bien meilleure

Voulez-vous plutôt préparer pour **Railway** ? C'est bien mieux que Vercel pour Django! 🚀