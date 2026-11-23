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
| 05/12/2026 | 09/12/2026 | |
| 30/12/2026 | 04/01/2027 | blocage « après » impossible (enchaîne avec la suivante) → ménage le jour même |
| 05/01/2027 | 12/01/2027 | |
| 01/10/2027 | 08/05/2028 | 7 mois : probablement une fermeture/indisponibilité Booking, à vérifier |
| 2028 (mai) | plusieurs nuits courtes | probablement des blocages Booking, à vérifier |

## Points à vérifier / idées
- Les « réservations » de 2027-2028 ressemblent à des dates fermées dans Booking : elles génèrent des messages de ménage inutiles.
- Le script ne vérifie pas les chevauchements entre blocages (ex. mai 2028).

## Journal / à faire
- 19/11/2026 : création de cette fiche dédiée.
- 23/11/2026 : arrivée des clients → fourmis partout (bout de pain oublié dans le placard au-dessus de la plaque à gaz). Clients ont aussi signalé des draps tachés. Message envoyé à la femme de ménage : vérifier qu'aucune nourriture ne reste dans les placards + javel sur les draps blancs/taches.

## Consignes ménage (rappelées à la femme de ménage)
- Vérifier qu'aucune nourriture ne reste dans les placards (risque de fourmis).
- Draps blancs : petit coup de javel, surtout s'il y a des taches.

## 🛒 À acheter pour la prochaine visite
- [ ] Combo serpillière + mop (acheter les deux ensemble)
