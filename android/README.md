# 📱 EMT Madrid - Android Application (TWA)

Application Android native pour EMT Madrid utilisant la technologie **Trusted Web Activity (TWA)**.

![Android](https://img.shields.io/badge/Android-5.0+-success)
![TWA](https://img.shields.io/badge/TWA-Enabled-blue)
![Package](https://img.shields.io/badge/Package-com.sellini.emt-orange)

## 📋 Table des Matières

- [Vue d'ensemble](#vue-densemble)
- [Prérequis](#prérequis)
- [Installation et Configuration](#installation-et-configuration)
- [Build de l'APK](#build-de-lapk)
- [Testing](#testing)
- [Déploiement sur Play Store](#déploiement-sur-play-store)
- [Maintenance](#maintenance)
- [Structure du Projet](#structure-du-projet)
- [Troubleshooting](#troubleshooting)

---

## Vue d'ensemble

### Qu'est-ce qu'une TWA ?

Une **Trusted Web Activity** permet d'afficher votre Progressive Web App dans une application Android native, sans barre d'adresse ni chrome de navigateur. L'application pointe vers:

```
https://ssellini.github.io/EMT/
```

### Spécifications

| Propriété | Valeur |
|-----------|--------|
| **Package Name** | `com.sellini.emt` |
| **App Name** | EMT Madrid - Horaires Bus |
| **Min SDK** | 21 (Android 5.0 Lollipop) |
| **Target SDK** | 34 (Android 14) |
| **Version Code** | 1 |
| **Version Name** | 1.0.0 |

### Avantages

✅ **Déploiement rapide** - L'app est prête à builder
✅ **Mises à jour automatiques** - Via GitHub Pages
✅ **Taille minimale** - ~500 KB (sans les icônes)
✅ **Performances natives** - Utilise Chrome natif
✅ **Pas de code dupliqué** - Partage le code avec la PWA

---

## Prérequis

### Logiciels Requis

#### 1. Java Development Kit (JDK 11+)

```bash
# Vérifier l'installation
java -version

# Ubuntu/Debian
sudo apt update
sudo apt install openjdk-11-jdk

# macOS
brew install openjdk@11

# Windows
# Télécharger depuis https://adoptium.net/
```

#### 2. Android SDK (Optionnel pour build - requis pour test)

```bash
# Option 1: Android Studio (recommandé)
# Télécharger depuis https://developer.android.com/studio

# Option 2: Command Line Tools
# Télécharger depuis https://developer.android.com/studio#command-tools
```

#### 3. Python 3.7+ (pour générer les icônes)

```bash
# Vérifier l'installation
python3 --version

# Installer les dépendances
pip install cairosvg pillow
```

### Compte Google Play Console

Pour publier l'app sur le Play Store:

1. Créer un compte développeur: https://play.google.com/console/signup
2. Payer les frais d'inscription: **25€** (une fois, valable à vie)
3. Attendre validation: 24-48h

---

## Installation et Configuration

### Étape 1: Générer les Icônes

```bash
cd /home/user/EMT/android

# Installer les dépendances Python
pip install cairosvg pillow

# Générer les icônes pour toutes les densités
python3 generate-icons.py
```

**Sortie attendue:**
```
📱 Generating Android launcher icons from icon.svg

🎨 MDPI density (48x48):
  Generating ic_launcher.png (48x48)...
  Generating ic_launcher_round.png (48x48)...
  ...

✅ All icons generated successfully!

📦 Play Store icon: /home/user/EMT/android/play-store-icon.png
📂 App icons: /home/user/EMT/android/app/src/main/res/mipmap-*
```

### Étape 2: Générer le Keystore de Signature

```bash
# Générer une nouvelle clé de signature
keytool -genkey -v \
  -keystore app/release.keystore \
  -alias emt-key \
  -keyalg RSA \
  -keysize 2048 \
  -validity 10000

# Répondre aux questions:
# - Mot de passe: [Choisir un mot de passe fort - NOTER PRÉCIEUSEMENT!]
# - Prénom et nom: Mohamed Sofien Sellini
# - Organisation: Sellini Apps
# - Ville: Madrid
# - État: Madrid
# - Code pays: ES
```

**⚠️ CRITIQUE:** Sauvegarder le keystore et le mot de passe!

```bash
# Backup du keystore
cp app/release.keystore ~/Backups/emt-android-release.keystore

# Noter le mot de passe dans un gestionnaire de mots de passe
# (1Password, LastPass, Bitwarden, etc.)
```

### Étape 3: Configurer Digital Asset Links

```bash
# Générer assetlinks.json avec l'empreinte SHA256 de votre keystore
./generate-assetlinks.sh

# Le script vous demandera le mot de passe du keystore
# et générera automatiquement ../.well-known/assetlinks.json
```

### Étape 4: Déployer assetlinks.json sur GitHub Pages

```bash
cd ..
git add .well-known/assetlinks.json
git commit -m "feat: Add Digital Asset Links for Android app"
git push origin main

# Attendre quelques minutes que GitHub Pages se mette à jour
```

### Étape 5: Vérifier Digital Asset Links

1. **Vérifier l'accessibilité:**
   ```bash
   curl https://ssellini.github.io/EMT/.well-known/assetlinks.json
   ```

2. **Valider avec l'outil Google:**
   - Aller sur: https://developers.google.com/digital-asset-links/tools/generator
   - Entrer:
     - Site web: `https://ssellini.github.io`
     - App package: `com.sellini.emt`
   - Cliquer sur "Generate Statement"
   - Vérifier que ça correspond à votre assetlinks.json

---

## Build de l'APK

### Build Release

```bash
cd /home/user/EMT/android

# Build l'APK de production signé
./gradlew assembleRelease

# L'APK sera généré dans:
# app/build/outputs/apk/release/app-release-unsigned.apk
```

### Signer l'APK

```bash
# Signer l'APK avec votre keystore
jarsigner -verbose \
  -sigalg SHA256withRSA \
  -digestalg SHA-256 \
  -keystore app/release.keystore \
  app/build/outputs/apk/release/app-release-unsigned.apk \
  emt-key

# Optimiser l'APK avec zipalign
zipalign -v 4 \
  app/build/outputs/apk/release/app-release-unsigned.apk \
  app/build/outputs/apk/release/app-release-signed.apk
```

### Build AAB (Android App Bundle - Recommandé pour Play Store)

```bash
# Build l'AAB (format préféré par Google Play)
./gradlew bundleRelease

# L'AAB sera généré dans:
# app/build/outputs/bundle/release/app-release.aab
```

**Pourquoi AAB ?**
- ✅ Taille de téléchargement réduite (Google génère des APK optimisés par appareil)
- ✅ Requis pour les nouvelles apps sur Play Store
- ✅ Play App Signing géré par Google

---

## Testing

### Test sur Émulateur

```bash
# Lancer Android Studio
android-studio

# Créer un émulateur (AVD):
# Tools > Device Manager > Create Virtual Device
# - Choisir un appareil (ex: Pixel 5)
# - Choisir une image système (ex: Android 11)
# - Finir la configuration

# Installer l'APK sur l'émulateur
adb install app/build/outputs/apk/release/app-release-signed.apk

# Lancer l'app
adb shell am start -n com.sellini.emt/com.google.androidbrowserhelper.trusted.LauncherActivity
```

### Test sur Appareil Physique

```bash
# 1. Sur votre téléphone Android:
# - Aller dans Paramètres > À propos du téléphone
# - Taper 7 fois sur "Numéro de build"
# - Activer "Options développeur" > "Débogage USB"

# 2. Connecter le téléphone via USB

# 3. Vérifier la connexion
adb devices

# 4. Installer l'APK
adb install app/build/outputs/apk/release/app-release-signed.apk

# 5. L'app apparaît dans le lanceur d'applications
```

### Checklist de Test

Vérifier que:

- [ ] L'app s'ouvre correctement
- [ ] Aucune barre d'adresse visible (fullscreen TWA)
- [ ] Splash screen s'affiche (logo EMT)
- [ ] Le site GitHub Pages se charge
- [ ] Navigation fonctionne (recherche d'arrêts)
- [ ] Favoris fonctionnent
- [ ] Mode sombre fonctionne
- [ ] Bouton retour fonctionne correctement
- [ ] Liens externes s'ouvrent dans le navigateur
- [ ] Géolocalisation demande permission
- [ ] Mode hors ligne fonctionne (Service Worker)
- [ ] Rafraîchissement automatique fonctionne
- [ ] Thème couleur correspond (bleu #2563eb)
- [ ] Status bar et navigation bar ont les bonnes couleurs

---

## Déploiement sur Play Store

### 1. Préparer les Assets

#### Icône de l'application (512x512)

```bash
# Déjà généré par generate-icons.py
ls play-store-icon.png
```

#### Feature Graphic (1024x500)

Créer une bannière promotionnelle avec:
- Logo EMT Madrid
- Texte: "Horaires Bus en Temps Réel"
- Couleurs: Bleu (#2563eb) et blanc

**Outils recommandés:**
- Canva: https://www.canva.com/
- Figma: https://www.figma.com/
- GIMP: https://www.gimp.org/

#### Screenshots (Minimum 2, recommandé 4-8)

**Dimensions téléphone:** 1080x1920 ou 1080x2340

**Écrans à capturer:**
1. Page d'accueil (recherche)
2. Résultats d'un arrêt avec horaires
3. Liste des favoris
4. Mode sombre activé
5. Détails d'un bus (optionnel)
6. Menu de partage (optionnel)

**Comment faire:**
```bash
# Option 1: Depuis téléphone Android
# Power + Volume Down

# Option 2: Depuis émulateur Android
# Cliquer sur l'icône caméra dans la barre latérale

# Option 3: Avec Chrome DevTools (simulation)
# F12 > Toggle Device Toolbar > Sélectionner "Pixel 5"
```

### 2. Créer l'Application sur Play Console

1. **Aller sur Play Console:**
   https://play.google.com/console/

2. **Créer une nouvelle application:**
   - Nom: **EMT Madrid - Horaires Bus**
   - Langue par défaut: **Français** (ou Espagnol)
   - Type: **Application**
   - Gratuit ou payant: **Gratuit**

3. **Remplir la fiche du Play Store:**
   ```
   Production > Fiche du Play Store

   Titre court (50 caractères):
   "EMT Madrid - Horaires Bus Temps Réel"

   Description courte (80 caractères):
   "Consultez les horaires des bus EMT Madrid en temps réel"

   Description complète:
   [Voir section ci-dessous pour le texte complet]

   Catégorie: Voyages et infos locales
   Email de contact: mohamedsofiensellini@gmail.com
   Site web: https://ssellini.github.io/EMT/
   ```

4. **Upload des assets graphiques:**
   - Icône de l'app: `play-store-icon.png` (512x512)
   - Feature graphic: Votre bannière (1024x500)
   - Screenshots: 2-8 images (1080x1920)

5. **Classification du contenu:**
   - Catégorie: Navigation
   - Partage de position: Oui (géolocalisation optionnelle)
   - Contenu généré par utilisateurs: Non
   - Achats dans l'app: Non
   - Publicités: Non
   - Classification: PEGI 3 (tout public)

6. **Public cible:**
   - Groupe d'âge: 18 ans et plus
   - S'adresse aux enfants: Non

### 3. Upload de l'AAB

```bash
Production > Nouvelle version

1. Signer avec Google Play App Signing: Oui (recommandé)

2. Upload AAB:
   - Glisser-déposer: app/build/outputs/bundle/release/app-release.aab

3. Notes de version (Version 1.0.0):

🚀 Version initiale

✨ Fonctionnalités :
• Recherche d'horaires en temps réel
• Gestion des favoris
• Mode sombre
• Rafraîchissement automatique
• Géolocalisation
• Mode hors ligne

4. Vérifier > Lancer
```

### 4. Délais de Publication

- **Tests internes:** Disponible en quelques minutes
- **Production (première soumission):** 1-7 jours (examen manuel Google)
- **Mises à jour suivantes:** Quelques heures généralement

---

## Maintenance

### Workflow de Mise à Jour

**✨ La beauté de TWA: Mises à jour automatiques !**

```bash
# Développement normal de la PWA
cd /home/user/EMT
vim js/app.js

# Commit et push
git add .
git commit -m "feat: Amélioration recherche"
git push origin main

# ✨ L'app Android se met à jour automatiquement !
# Aucune action supplémentaire nécessaire
```

### Quand Republier l'APK ?

Vous devez rebuild et republier **UNIQUEMENT** si vous changez:

- ✅ Nom de l'application
- ✅ Icône de l'application
- ✅ Couleur de thème principale
- ✅ URL de départ (start_url)
- ✅ Orientation (portrait/landscape)
- ✅ Configuration des permissions
- ✅ Package name (⚠️ JAMAIS recommandé!)

**Pour tout le reste (99% des cas):** Pas besoin de republier ! 🎉

### Republier une Mise à Jour

```bash
# 1. Modifier app/build.gradle
# Incrémenter versionCode et versionName
defaultConfig {
    versionCode 2        # Était 1
    versionName "1.1.0"  # Était "1.0.0"
}

# 2. Rebuild l'AAB
./gradlew bundleRelease

# 3. Aller sur Play Console
# Production > Créer une version

# 4. Upload le nouveau AAB

# 5. Ajouter notes de version

# 6. Vérifier > Lancer
```

### Monitoring avec Play Console

**Statistiques disponibles:**

```
Tableau de bord > Statistiques

📊 Métriques:
- Installations actives
- Installations / Désinstallations quotidiennes
- Évaluations et avis utilisateurs
- Crashs et ANR (Application Not Responding)
- Performances (temps de chargement)
- Utilisation par pays
- Utilisation par version Android
- Appareils les plus utilisés
```

**Alertes automatiques:**

- ⚠️ Taux de crash élevé (>2%)
- ⚠️ Avis négatifs en augmentation
- ⚠️ Problèmes de politique Google
- ⚠️ Mise à jour SDK requise

---

## Structure du Projet

```
android/
├── app/
│   ├── build.gradle                    # Config Gradle de l'app
│   ├── proguard-rules.pro             # Règles de minification
│   ├── release.keystore               # Clé de signature (PRIVÉ!)
│   └── src/
│       └── main/
│           ├── AndroidManifest.xml    # Manifest Android
│           ├── res/
│           │   ├── values/
│           │   │   ├── strings.xml    # Strings de l'app
│           │   │   ├── colors.xml     # Couleurs
│           │   │   └── styles.xml     # Thèmes
│           │   ├── drawable/
│           │   │   ├── splash_screen.xml  # Splash screen
│           │   │   └── ic_launcher_foreground.xml
│           │   ├── xml/
│           │   │   └── file_paths.xml # FileProvider paths
│           │   ├── mipmap-mdpi/       # Icônes 48x48
│           │   ├── mipmap-hdpi/       # Icônes 72x72
│           │   ├── mipmap-xhdpi/      # Icônes 96x96
│           │   ├── mipmap-xxhdpi/     # Icônes 144x144
│           │   ├── mipmap-xxxhdpi/    # Icônes 192x192
│           │   └── mipmap-anydpi-v26/ # Icônes adaptatives
│           └── java/                  # Code Java (vide pour TWA)
├── build.gradle                       # Config Gradle racine
├── settings.gradle                    # Settings Gradle
├── gradle.properties                  # Propriétés Gradle
├── gradlew                           # Wrapper Gradle (Unix)
├── gradlew.bat                       # Wrapper Gradle (Windows)
├── gradle/
│   └── wrapper/
│       └── gradle-wrapper.properties
├── generate-icons.py                 # Script génération icônes
├── generate-assetlinks.sh           # Script assetlinks.json
├── play-store-icon.png              # Icône Play Store (512x512)
├── .gitignore                       # Git ignore
└── README.md                        # Cette documentation
```

---

## Troubleshooting

### Problème 1: Digital Asset Links Échoue

**Symptôme:**
```
L'app s'ouvre avec une barre d'adresse Chrome visible
```

**Solutions:**

```bash
# 1. Vérifier que le fichier est accessible
curl https://ssellini.github.io/EMT/.well-known/assetlinks.json

# 2. Vérifier le format JSON
cat ../.well-known/assetlinks.json | jq .

# 3. Vérifier l'empreinte SHA256
keytool -list -v -keystore app/release.keystore -alias emt-key

# 4. Valider avec l'outil Google
# https://developers.google.com/digital-asset-links/tools/generator

# 5. Attendre 24-48h (cache Google)

# 6. Forcer le refresh
# Désinstaller l'app + Clear data Chrome + Réinstaller
```

### Problème 2: Build Gradle Échoue

**Symptôme:**
```bash
./gradlew assembleRelease
# ERROR: JAVA_HOME not set
```

**Solution:**

```bash
# Ubuntu/Debian
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64
echo 'export JAVA_HOME=/usr/lib/jvm/java-11-openjdk-amd64' >> ~/.bashrc

# macOS
export JAVA_HOME=$(/usr/libexec/java_home -v 11)
echo 'export JAVA_HOME=$(/usr/libexec/java_home -v 11)' >> ~/.zshrc

# Windows
# Panneau de configuration > Système > Variables d'environnement
# JAVA_HOME = C:\Program Files\Java\jdk-11
```

### Problème 3: Génération d'Icônes Échoue

**Symptôme:**
```bash
python3 generate-icons.py
# ModuleNotFoundError: No module named 'cairosvg'
```

**Solution:**

```bash
# Installer les dépendances Python
pip install cairosvg pillow

# Sur Ubuntu, installer cairo système
sudo apt install libcairo2-dev

# Sur macOS
brew install cairo pkg-config

# Réessayer
python3 generate-icons.py
```

### Problème 4: L'App ne Se Charge Pas

**Symptôme:**
```
Écran blanc ou "Site can't be reached"
```

**Solutions:**

```bash
# 1. Vérifier que GitHub Pages fonctionne
curl https://ssellini.github.io/EMT/

# 2. Vérifier la connexion internet du téléphone

# 3. Vérifier le defaultUrl dans app/build.gradle
cat app/build.gradle | grep defaultUrl

# 4. Clear cache de l'app
# Paramètres > Apps > EMT Madrid > Stockage > Vider le cache

# 5. Réinstaller l'app
adb uninstall com.sellini.emt
adb install app/build/outputs/apk/release/app-release-signed.apk
```

### Problème 5: Géolocalisation ne Fonctionne Pas

**Solutions:**

```bash
# 1. Vérifier les permissions dans AndroidManifest.xml
grep "LOCATION" app/src/main/AndroidManifest.xml

# 2. Vérifier que l'utilisateur a accordé la permission
# Paramètres > Apps > EMT Madrid > Autorisations > Position

# 3. Tester dans Chrome mobile d'abord
# Si ça marche dans Chrome mais pas dans TWA, problème de config

# 4. Vérifier que HTTPS est bien utilisé
# TWA requiert HTTPS pour la géolocalisation
```

### Problème 6: Rejet sur Play Store

**A. Politique de confidentialité manquante**

```bash
# Solution: Créer une page privacy policy
# Ajouter l'URL dans Play Console
```

**B. Icône non conforme**

```bash
# Solution: Régénérer l'icône avec bonne résolution
python3 generate-icons.py
```

**C. Screenshots insuffisants**

```
Minimum 2 screenshots requis
Recommandé: 4-8 screenshots
```

---

## Ressources

### Documentation

- **TWA Guide:** https://developer.chrome.com/docs/android/trusted-web-activity/
- **Play Console:** https://support.google.com/googleplay/android-developer
- **Digital Asset Links:** https://developers.google.com/digital-asset-links
- **Android Developers:** https://developer.android.com/

### Outils

- **Asset Links Generator:** https://developers.google.com/digital-asset-links/tools/generator
- **Android Studio:** https://developer.android.com/studio
- **Play Console:** https://play.google.com/console/

### Support

- **Email:** mohamedsofiensellini@gmail.com
- **GitHub:** https://github.com/ssellini/EMT
- **Issues:** https://github.com/ssellini/EMT/issues

---

## Notes de Sécurité

### 🔑 Keystore

**CRITIQUE:** Le fichier `app/release.keystore` est votre clé de signature.

⚠️ **À FAIRE:**
- ✅ Backup dans multiple endroits (cloud, disque externe)
- ✅ Noter le mot de passe dans un gestionnaire sécurisé
- ✅ Ne JAMAIS commiter dans Git (déjà dans .gitignore)

⚠️ **Si vous perdez le keystore:**
- ❌ Impossible de mettre à jour l'app
- ❌ Obligation de publier une nouvelle app
- ❌ Perte des utilisateurs et avis

---

## Licence

Ce projet est sous licence MIT. Voir le fichier `../LICENSE` pour plus de détails.

---

**Version 1.0.0** - Novembre 2024

Développé avec ❤️ à Madrid

🚌 **EMT Madrid - Horaires Bus en Temps Réel**
