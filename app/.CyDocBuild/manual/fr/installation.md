---
id: installation
title: Installation et modèles
description: Préparez le programme, les moteurs et les modèles facultatifs.
section: Guide
order: 5
parent: overview
previous: overview#getting-started
next: guide-lisez-moi
sourceRevision: eb8b85f04e1ef322
---

## Démarrer l’application {#start}

Ouvrez `CyTools_Storyboard.exe` sous Windows. Si l’environnement privé manque, suivez [Fonctions et installation](doc:guide-readme). Les lanceurs et besoins des moteurs varient selon l’application ; un dossier de sources copié n’est pas nécessairement une installation portable.

### Installer et mettre à jour avec CyInstaller {#cyinstaller-releases}

Les installateurs Windows et Linux .run/.deb sont disponibles via [les releases GitHub](https://github.com/MrMybal/CyTools_Storyboard/releases/latest). Le ZIP portable complet contient son moteur de mise à jour et fonctionne dans un dossier accessible en écriture. Ouvrez **Mises à jour** pour utiliser CyInstaller dans cette copie. Le moteur vérifie les téléchargements GitHub en HTTPS avec SHA-256. Le paquet Debian passe par APT et stocke les données de travail dans le dossier XDG de l’utilisateur. Pour le premier passage à CyInstaller, utilisez un dossier distinct et conservez une sauvegarde externe des données.

## Moteurs et modèles {#models}

Le montage des planches et des mises en place ne nécessite pas de modèle d’image. La génération d’images exige un environnement ComfyUI distinct, des poids Qwen-Image compatibles et un GPU NVIDIA adapté. L’export d’un film MiniMax H3 prépare un transfert ; l’inférence H3 est effectuée par l’outil destinataire.

Lisez la licence et la source affichées pour chaque composant avant téléchargement. Si l’accès est restreint, ouvrez la page officielle du modèle, obtenez l’accès avec votre compte et connectez-vous localement. Ne collez pas vos identifiants dans les réglages de génération.

## Stockage {#storage}

Séparez les données et les poids des modèles des fichiers de l’application. Vérifiez le dossier d’installation et l’espace disque avant un téléchargement volumineux. Modifier le cache de téléchargement ne déplace pas les modèles existants.

## Modèles partagés avec CyModelHub {#shared-models}

Installez [CyModelHub](https://github.com/MrMybal/CyModelHub) séparément pour partager
les modèles sur cet ordinateur. Au démarrage, l’application enregistre les modèles
persistants qu’elle détecte. Un modèle compatible et vérifié peut être utilisé à son
emplacement actuel. Ouvrez **Options → Modèles partagés** pour consulter la dernière
synchronisation, voir les erreurs ou actualiser le catalogue. Les modèles existants
restent utilisables si le Hub est indisponible.

Dans la CLI ou via MCP, utilisez `model_hub_sync_status` pour consulter le résultat,
`model_hub_sync` pour actualiser et `model_hub_check` pour vérifier la disponibilité
et l’intégrité d’un modèle.
