# Rapport d'audit - TechSud AEGIS
Date : 17.04.2026
Auditeur : Clement
Groupe : GroupeClem2

## 1. Contexte
TechSud est une PME ayant subi une compromission.
Ce rapport présente les mesures de sécuritsation mises en place sur l'infrastructure Linux.

## 3. Mesures de sécurisation
### Firewall (UFW)
- Politique par défaut : deny incoming
- Port 2222/tcp : autorisé (SSH)
- Port 80/tcp : autorisé (HTTP)
- Port 443/tcp : autorisé (HTTPS)

### Durcissement SSH
- Port custom : 2222
- PermitRootlogin : no
- PasswordAuthentication : no
- PubkeyAuthentication : yes
- MaxAuthTries : 3

### Fail2Ban
- Jail sshd active
- maxretry : 3
- bantime : 3600s
- findtime : 600s

### Utilisateurs
-Compte root verrouillé
- Utilisateur auditeur créé
- Droits sudo limités

## 4. Résultats de l'audit
- Script Python exécuté avec succès
- Services actifs : ssh, fail2ban, cron
- Ports ouvert : 2222 (SSH sécurisé)
- Export JSON généré : scripts/audit.json

## 5. Recommandation RGPD
- Chiffrer les données sensibles au repos
- Mettre en place une politique de mots de passe
- Journaliser les accès aux données personnelles
- effectuer des audits réguliers
- nommer un DPO ( délégué à la protection des donnees)

## 6. conclusion 
l'infrastrcutre TechSud a été sécurisée selon les bonnes pratiques. Les risques principaux ont été mitigés.
