<div align="center">
  <h1>🎵 Spotify AdBlock Manager</h1>
  <p><b>Un bloqueur de publicités simple, élégant et optimisé pour Spotify Windows.</b></p>
  <p><i>Créé par <b>TikTakkk</b> pour la communauté. Parfait pour écouter sa musique tranquillement sans payer Premium.</i></p>
  
  ![Platform](https://img.shields.io/badge/Platform-Windows-blue.svg)
  ![Performance](https://img.shields.io/badge/Performance-0%25_CPU%2FRAM-brightgreen.svg)
  ![License](https://img.shields.io/badge/License-Open_Source-green.svg)
</div>

---

## ✨ Pourquoi utiliser ce bloqueur ?
La plupart des bloqueurs de pubs pour Spotify tournent en arrière-plan et consomment de la mémoire (RAM) et du processeur (CPU). 

Ce programme est différent : il modifie le fichier système `hosts` de Windows pour bloquer les serveurs de publicités à la racine.
- 🚀 **0% de consommation en arrière-plan** : Une fois activé, vous pouvez fermer l'application, le blocage reste actif !
- 🎯 **100% Efficace** : Bloque les pubs audio, les bannières et les vidéos.
- 🎨 **Interface Premium** : Un design propre en "Dark Mode" pour gérer le blocage facilement.
- 🛡️ **Sans Risque** : Crée une sauvegarde automatique pour revenir en arrière en un clic.

## 📦 Téléchargement et Installation

### Utilisation Facile (Recommandée)
Pas besoin de s'y connaitre en code, tout est prêt !
1. Téléchargez ou ouvrez le fichier **`Spotify_AdBlock_Manager.exe`**.
2. Lancez l'application. *(Windows demandera les droits administrateur, c'est obligatoire pour modifier le fichier réseau de l'ordinateur).*
3. Cliquez sur le bouton **ACTIVER LE BLOCAGE**.
4. Fermez et rouvrez Spotify. Profitez de votre musique ! 🎧

### Utilisation pour les curieux/développeurs
Le code source complet est disponible dans le dossier `src/` pour ceux qui veulent voir comment ça marche ou modifier le code.
- `spotify_adblock_manager.py` : Le code Python avec l'interface graphique.
- `setup_blocker.ps1` : L'alternative pure en PowerShell.

> **Prérequis pour le code source :** 
> Si vous utilisez la version Python, vous aurez besoin d'installer `tkinter` (généralement inclus avec Python).

---

## 📸 Aperçu

<img width="396" height="599" alt="screen" src="https://github.com/user-attachments/assets/bcac0656-9986-4a2b-9329-c9dcca1357e2" />

L'application agit comme un interrupteur intelligent :
- **Bouton Vert** : Ajoute la liste noire des serveurs de pub et vide le cache DNS.
- **Bouton Rouge** : Restaure votre fichier Windows d'origine (les pubs reviennent).

---

## 🤝 Contribuer & Remerciements
Ce projet est open-source et destiné à aider ceux qui n'ont pas les moyens de payer l'abonnement Premium.  
N'hésitez pas à partager l'outil, ouvrir une *Issue* si une pub arrive à passer (les serveurs Spotify changent parfois), ou proposer des améliorations via une *Pull Request*.

<p align="center">Made with ❤️ by <b>TikTakkk</b></p>

