# 🚀 FastAPI Trading Bot - Deploy on Railway

Ce projet est un backend d’analyse technique crypto avec FastAPI, Docker et MySQL.  
Il est prêt pour un **déploiement en un clic sur Railway**.

---

## ✅ Fonctionnalités
- Signal RSI / EMA / Bollinger pour cryptos (ex: `/signals/FET-USD`)
- Sauvegarde des ordres en base MySQL
- Ordres Binance exécutables via API (`/binance/place`)
- Scheduler intégré (scan automatique des cryptos)
- Structure modulaire & bonnes pratiques SOLID

---

## 🚀 Déploiement sur Railway

### 1. Préparer le projet

- Pousse ce projet sur **GitHub**
- Rends-toi sur [https://railway.app](https://railway.app)
- Clique **New Project → Deploy from GitHub Repo**

### 2. Configuration Railway

- Railway va détecter automatiquement le `Dockerfile`
- Va dans l’onglet **Variables** et ajoute :

```
BINANCE_API_KEY=ta_clé
BINANCE_SECRET_KEY=ton_secret
DATABASE_URL=mysql+pymysql://user:password@host:port/db_name
```

> Tu peux retrouver les infos MySQL depuis l’onglet “Database” de Railway

### 3. Tester l’API

Accède à `https://ton-projet.up.railway.app/ping`  
Puis teste :

- `GET /signals/FET-USD`
- `POST /binance/place` (en JSON avec symbol, side, quantity…)

---

## ⚠️ Conseils

- Ne pousse pas ton `.env` (il est ignoré par `.dockerignore`)
- Les tâches `cron` doivent être managées manuellement (ou via une app séparée)
- Utilise `apscheduler` ou un worker distinct si nécessaire

---

Déploie ton bot de signaux crypto 100% Python 🚀
