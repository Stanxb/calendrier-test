# Aquamarine — appartement à Grand Baie (Grand B)

Ce dépôt et cette session sont dédiés à **Aquamarine**, l'appartement que Stan gère à Grand B.
Toute info, tâche ou automatisation liée à Aquamarine se note ici.
Répondre en français.

## Fiche de l'appartement
_À compléter avec les infos fournies par Stan (adresse, accès, wifi, équipe de ménage, tarifs, règles, contacts…)._

## Automatisation en place (ce dépôt)
- `check_bookings.py`, lancé **toutes les heures** par GitHub Actions (`.github/workflows/run.yml`) :
  - lit le calendrier iCal de **Booking.com** (secret `BOOKING_ICAL_URL`) ;
  - envoie un **WhatsApp** via CallMeBot (secrets `WHATSAPP_PHONE`, `CALLMEBOT_APIKEY`) :
    - nouvelle réservation → demande de prévoir le **ménage** le jour du check-out ;
    - réservation annulée → prévient que le ménage n'est plus nécessaire ;
    - blocage impossible → alerte si les jours tampons sont déjà réservés ;
  - génère `docs/blocked.ics` : bloque **1 jour avant** le check-in et **2 jours après** le check-out (à réimporter dans Booking / autres plateformes pour bloquer ces dates).
- `seen.json` = réservations déjà signalées ; `active.json` = réservations en cours (pour détecter les annulations).

## Réservations connues (déduites de `docs/blocked.ics`, au 19/11/2026)
| Check-in | Check-out | Remarque |
|---|---|---|
| 23/11/2026 | 30/11/2026 | |
| 07/12/2026 | 09/12/2026 | (initialement 05/12, réémise par Booking) |
| 25/12/2026 | 29/12/2026 | ajoutée le 07/12 ; ménage prévu le **29/12** (confirmé par la femme de ménage). Enchaîne avec l'arrivée du 30/12 |
| 30/12/2026 | 04/01/2027 | blocage « après » impossible (enchaîne avec la suivante) → ménage le jour même |
| 05/01/2027 | 12/01/2027 | |
| 01/10/2027 | 08/05/2028 | 7 mois : probablement une fermeture/indisponibilité Booking, à vérifier |
| 2028 (mai) | plusieurs nuits courtes | probablement des blocages Booking, à vérifier |

## Points à vérifier / idées
- ✅ Corrigé le 07/12/2026 : fausses notifications. Booking réémet chaque jour un nouvel UID pour un séjour en cours, et ajoute des fermetures automatiques à ~18 mois (2028). Le script identifie maintenant une réservation par sa **date de check-out** et ignore check-in > 365 jours ou séjour > 30 nuits.
- Le script ne vérifie pas les chevauchements entre blocages (ex. mai 2028).

## Journal / à faire
- 19/11/2026 : création de cette fiche dédiée.
- 23/11/2026 : arrivée des clients → fourmis partout (bout de pain oublié dans le placard au-dessus de la plaque à gaz). Clients ont aussi signalé des draps tachés. Message envoyé à la femme de ménage : vérifier qu'aucune nourriture ne reste dans les placards + javel sur les draps blancs/taches.

- 25/11/2026 : réponse vocale de la femme de ménage :
  - Placards du haut : elle les fait **1 fois par mois** (dernière fois ~7-8 nov, prochaine en déc.), pas à chaque check-out. Problème de santé (pieds enflés), difficile de monter sur une chaise. Elle propose qu'on cherche quelqu'un d'autre si c'est bloquant. Un peu déçue du reproche.
  - Taches sur les draps = **taches de sang** (draps + taies). Javel en machine puis lavage à la main : les taches restent → acheter un produit plus fort.
  - Elle ne sait plus où sont les **clés du placard à draps** (dans la chambre) → lui réexpliquer. Prochain passage dimanche ou lundi : si les draps restent tachés, elle les met de côté et utilise des draps neufs du placard.

- 25/11/2026 : réponse de Stan : le placard au-dessus de la plaque est à hauteur de tête (pas besoin de chaise) → à vérifier **à chaque passage**.

- 27/11/2026 : avis de la résidence (Aquamarine Villas) : pénurie d'eau, distribution limitée à 6h-8h et 18h-20h. L'appartement a un **réservoir** → normalement pas de souci pour les clients. Message envoyé aux locataires.

- 07/12/2026 : nouvelle réservation du 25/12 au 29/12 (confirmée dans Booking). La femme de ménage passe le 29/12.

## Consignes ménage (rappelées à la femme de ménage)
- Vérifier qu'aucune nourriture ne reste dans les placards (risque de fourmis). Placard au-dessus de la plaque (hauteur de tête) : **à chaque passage**. Autres placards du haut : 1 fois/mois.
- Draps blancs : petit coup de javel, surtout s'il y a des taches.

## 🛒 À acheter pour la prochaine visite
- [ ] Combo serpillière + mop (acheter les deux ensemble)
- [ ] Détachant puissant pour taches de sang (la javel ne suffit pas)
- [ ] Éventuellement des draps blancs de rechange (si ceux tachés sont perdus)
