# Contenu des publications TikTok — 7 variantes par créneau, tournantes sur 14 jours
U = {'squad': 'eipdecision.be/squad-maths-ceb', 'gusta': 'eipdecision.be/gustavita',
     'rdv': 'rdv.eipdecision.be', 'agaspi': 'antigaspi.eipdecision.be', 'elya': ''}

SQ_SUB = "Les maths du CEB, à son rythme, avec une aide pas à pas.<br><b>29,90 € TTC</b> · accès jusqu'au 31 août 2027"
GU_SUB = "Votre coach marche et repas.<br><b>29,90 € par an</b> · rien ne se renouvelle tout seul"
RD_SUB = "Publiez gratuitement vos créneaux libres.<br>Vous ne payez que <b>1 € par rendez-vous</b> réservé."
AGC_SUB = "Publiez vos invendus en quelques secondes.<br><b>Dès 0,40 € par panier vendu</b> · sans abonnement"
AGK_SUB = "Invendus des commerces du quartier.<br><b>−40 % minimum</b> · réservez en ligne, payez sur place"

C = {
 ('squad', 12): [
  dict(kick="Idée Saint-Nicolas", hook="Un cadeau qui sert vraiment.", tags="#CEB2027 #SaintNicolas"),
  dict(kick="Idée cadeau", hook="Offrez un coup de pouce pour le CEB.", tags="#CEB2027 #ideecadeau"),
  dict(kick="6e primaire", hook="En septembre, direction le secondaire.", tags="#CEB2027 #6eprimaire"),
  dict(kick="Bon cadeau imprimable", hook="Prêt à glisser sous le sapin.", tags="#CEB2027 #ideecadeau"),
  dict(kick="Maths du CEB", hook="Fractions, mesures, problèmes : pas à pas.", tags="#CEB2027 #maths"),
  dict(kick="6e primaire", hook="Les maths du CEB, ça se prépare.", tags="#CEB #6eprimaire"),
  dict(kick="Idée cadeau", hook="Un cadeau utile pour toute l'année.", tags="#CEB2027 #ideecadeau"),
 ],
 ('squad', 18): [
  dict(kick="Ce soir", hook="Un petit entraînement avant le souper ?", tags="#CEB2027 #maths"),
  dict(kick="Parents", hook="Réviser sans pression, à son rythme.", tags="#CEB #parents"),
  dict(kick="Maths du CEB", hook="Il bloque ? On reprend pas à pas.", tags="#CEB2027 #maths"),
  dict(kick="Ce soir", hook="Les révisions, en plus serein.", tags="#CEB #6eprimaire"),
  dict(kick="Parents", hook="Entraîner son enfant, simplement.", tags="#CEB2027 #parents"),
  dict(kick="Maths du CEB", hook="Testez la démo, c'est gratuit.", tags="#CEB2027 #maths"),
  dict(kick="Ce soir", hook="Un exercice de plus vers le secondaire.", tags="#CEB #6eprimaire"),
 ],
 ('gusta', 12): [
  dict(kick="Avant les fêtes", hook="Arriver en forme aux fêtes ?", tags="#bienetre #marche"),
  dict(kick="Pause de midi", hook="Et si vous marchiez après le repas ?", tags="#marche #bienetre"),
  dict(kick="Avant les fêtes", hook="Des repas plus équilibrés, sans régime.", tags="#bienetre #equilibre"),
  dict(kick="Pause de midi", hook="Bouger un peu chaque jour.", tags="#marche #hygienedevie"),
  dict(kick="Avant les fêtes", hook="Prendre soin de soi, pas à pas.", tags="#bienetre #hygienedevie"),
  dict(kick="Pause de midi", hook="Votre assiette, en plus simple.", tags="#equilibre #bienetre"),
  dict(kick="Avant les fêtes", hook="De bonnes habitudes avant le réveillon.", tags="#hygienedevie #marche"),
 ],
 ('gusta', 18): [
  dict(kick="Ce soir", hook="Une petite marche avant le souper ?", tags="#marche #bienetre"),
  dict(kick="Ce soir", hook="Un souper léger, sans se priver.", tags="#equilibre #bienetre"),
  dict(kick="Fin de journée", hook="Décompresser en marchant.", tags="#marche #hygienedevie"),
  dict(kick="Ce soir", hook="Un coach dans votre poche.", tags="#bienetre #marche"),
  dict(kick="Fin de journée", hook="Un pas de plus vers vos objectifs.", tags="#hygienedevie #marche"),
  dict(kick="Ce soir", hook="Bien manger, sans compliquer.", tags="#equilibre #hygienedevie"),
  dict(kick="Fin de journée", hook="Et demain, on continue ?", tags="#bienetre #marche"),
 ],
 ('rdv', 12): [
  dict(kick="Coiffeurs, instituts, ongleries", hook="Vos créneaux vides deviennent des clients.", tags="#coiffure #esthetique"),
  dict(kick="Professionnels", hook="Un rendez-vous annulé ? Remplissez-le.", tags="#salondecoiffure #institutdebeaute"),
  dict(kick="Restaurants et salons", hook="Une table libre ce soir ? Publiez-la.", tags="#restaurant #Mons"),
  dict(kick="Professionnels", hook="Plus de trou dans votre agenda.", tags="#esthetique #coiffure"),
  dict(kick="Bien-être et spa", hook="Une heure libre, une cliente de plus.", tags="#spa #bienetre"),
  dict(kick="Professionnels", hook="Sans abonnement. Vous payez au résultat.", tags="#coiffure #commercelocal"),
  dict(kick="Coiffeurs, instituts, ongleries", hook="Vos heures creuses valent de l'or.", tags="#onglerie #institutdebeaute"),
 ],
 ('rdv', 18): [
  dict(kick="Fin de journée", hook="Demain, combien de créneaux vides ?", tags="#coiffure #esthetique"),
  dict(kick="Professionnels", hook="Publiez vos créneaux libres en 1 minute.", tags="#salondecoiffure #Mons"),
  dict(kick="Fin de journée", hook="Un trou dans l'agenda de demain ?", tags="#institutdebeaute #onglerie"),
  dict(kick="Professionnels", hook="Remplissez vos heures creuses.", tags="#esthetique #commercelocal"),
  dict(kick="Fin de journée", hook="Votre fauteuil vide vous coûte cher.", tags="#coiffure #barbier"),
  dict(kick="Professionnels", hook="Des clientes près de chez vous.", tags="#institutdebeaute #Mons"),
  dict(kick="Fin de journée", hook="Préparez dès ce soir les créneaux de demain.", tags="#esthetique #coiffure"),
 ],
 ('agaspi', 12): [
  dict(kick="Commerçants", hook="Vos invendus deviennent des ventes.", tags="#antigaspi #commercelocal"),
  dict(kick="Boulangers, primeurs, snacks", hook="Ne jetez plus, vendez.", tags="#antigaspi #boulangerie"),
  dict(kick="Commerçants", hook="Vos invendus du jour méritent mieux.", tags="#antigaspi #commercelocal"),
  dict(kick="Commerçants", hook="Sans abonnement, sans carte bancaire.", tags="#antigaspi #commercant"),
  dict(kick="Primeurs et épiceries", hook="Vos fruits et légumes trouvent preneur.", tags="#antigaspi #primeur"),
  dict(kick="Commerçants", hook="Le client paie chez vous, au comptoir.", tags="#antigaspi #commercelocal"),
  dict(kick="Sandwicheries, traiteurs", hook="Fin de service ? Écoulez vos invendus.", tags="#antigaspi #traiteur"),
 ],
 ('agaspi', 18): [
  dict(kick="Bons plans", hook="Les invendus du quartier à −40 % minimum.", tags="#antigaspi #bonplan"),
  dict(kick="Ce soir", hook="Le pain du jour, à petit prix.", tags="#antigaspi #bonplan"),
  dict(kick="Bons plans", hook="Réservez en ligne, payez sur place.", tags="#antigaspi #petitbudget"),
  dict(kick="Ce soir", hook="Moins cher, et zéro gaspillage.", tags="#antigaspi #bonplan"),
  dict(kick="Bons plans", hook="Sans carte bancaire, sans surprise.", tags="#antigaspi #petitbudget"),
  dict(kick="Ce soir", hook="Les commerces de votre coin vous attendent.", tags="#antigaspi #commercelocal"),
  dict(kick="Bons plans", hook="Bien manger sans se ruiner.", tags="#antigaspi #bonplan"),
 ],
}
DEF = {
 ('squad', 12): dict(sub=SQ_SUB, chips=["Bon cadeau imprimable", "Pas à pas"], cta="Démo gratuite : scannez", foot="Squad Révision Maths CEB n'est pas un outil officiel de la Fédération Wallonie-Bruxelles."),
 ('squad', 18): dict(sub=SQ_SUB, chips=["Fractions", "Mesures", "Problèmes"], cta="Démo gratuite : scannez", foot="Squad Révision Maths CEB n'est pas un outil officiel de la Fédération Wallonie-Bruxelles."),
 ('gusta', 12): dict(sub=GU_SUB, chips=["Marche", "Repas", "Sans abonnement"], cta="Découvrir : scannez"),
 ('gusta', 18): dict(sub=GU_SUB, chips=["Marche", "Repas", "Sans abonnement"], cta="Découvrir : scannez"),
 ('rdv', 12): dict(sub=RD_SUB, chips=["Beauté & soins", "Bien-être & spa", "Tables"], cta="Inscrivez votre salon : scannez"),
 ('rdv', 18): dict(sub=RD_SUB, chips=["Sans abonnement", "1 € par rendez-vous"], cta="Inscrivez votre salon : scannez"),
 ('agaspi', 12): dict(sub=AGC_SUB, chips=["Boulangeries", "Primeurs", "Snacks"], cta="Inscrivez votre commerce : scannez"),
 ('agaspi', 18): dict(sub=AGK_SUB, chips=["Sans carte bancaire", "Paiement sur place"], cta="Trouvez les bons plans : scannez"),
}
CAP = {
 ('squad', 12): "{hook} Les maths du CEB, à son rythme. 29,90 € TTC, accès jusqu'au 31 août 2027. Démo gratuite : scannez le code ou lien en bio. {tags}",
 ('squad', 18): "{hook} Entraînement aux maths du CEB, pas à pas. Démo gratuite : scannez le code ou lien en bio. {tags}",
 ('gusta', 12): "{hook} Gustavita, votre coach marche et repas. 29,90 € par an, rien ne se renouvelle tout seul. Scannez le code ou lien en bio. {tags}",
 ('gusta', 18): "{hook} Gustavita, votre coach marche et repas. Scannez le code ou lien en bio. {tags}",
 ('rdv', 12): "{hook} Publiez gratuitement vos créneaux libres, vous ne payez que 1 € par rendez-vous réservé. Scannez le code ou lien en bio. {tags}",
 ('rdv', 18): "{hook} Publiez gratuitement vos créneaux libres sur RDV Bons Plans. Scannez le code ou lien en bio. {tags}",
 ('agaspi', 12): "{hook} Anti-Gaspi du Coin : dès 0,40 € par panier vendu, sans abonnement, paiement au comptoir. Scannez le code ou lien en bio. {tags}",
 ('agaspi', 18): "{hook} Les invendus des commerces du coin à −40 % minimum. Réservez en ligne, payez sur place. Scannez le code ou lien en bio. {tags}",
}

def post(p, h, day):
    v = dict(C[(p, h)][day % 7]); d = DEF[(p, h)]
    v.update({k: d[k] for k in d}); v['p'] = p; v['url'] = U[p]
    v['caption'] = CAP[(p, h)].format(hook=v['hook'], tags=v['tags'])
    return v

U['elya'] = 'elya-production-76edcec0.up.railway.app'
C[('elya', 12)] = [
  dict(kick="Annonce client", hook="Je cherche une babysitter mercredi soir.", tags="#babysitting #parents"),
  dict(kick="Annonce client", hook="Quelqu'un pour promener mon chien le midi ?", tags="#petsitting #chien"),
  dict(kick="Annonce client", hook="Cours de maths pour mon fils de 12 ans.", tags="#courspartculiers #parents"),
  dict(kick="Annonce client", hook="Une partie de cartes avec ma mère, le jeudi ?", tags="#aines #compagnie"),
  dict(kick="Annonce client", hook="Besoin d'aide pour monter une armoire.", tags="#bricolage #maison"),
  dict(kick="Annonce client", hook="Qui peut m'aider à installer WhatsApp ?", tags="#numerique #aides"),
  dict(kick="Annonce client", hook="Babysitter pour samedi soir, deux enfants.", tags="#babysitting #sortie"),
]
C[('elya', 18)] = [
  dict(kick="Annonce intervenant", hook="Étudiante, je garde vos enfants le soir.", tags="#babysitting #etudiant"),
  dict(kick="Annonce intervenant", hook="J'adore les chiens : promenades en semaine.", tags="#petsitting #etudiant"),
  dict(kick="Annonce intervenant", hook="Je donne des cours de maths à domicile.", tags="#courspartculiers #etudiant"),
  dict(kick="Annonce intervenant", hook="Bricoleur, je monte vos meubles.", tags="#bricolage #jobs"),
  dict(kick="Annonce intervenant", hook="Je tiens compagnie à vos parents.", tags="#aines #compagnie"),
  dict(kick="Annonce intervenant", hook="J'aide les aînés avec leur smartphone.", tags="#numerique #etudiant"),
  dict(kick="Annonce intervenant", hook="Babysitting en anglais ou néerlandais.", tags="#babysitting #langues"),
]
DEF[('elya', 12)] = dict(sub="Vous aussi, publiez votre demande.<br><b>Vous choisissez qui vient chez vous.</b>", chips=["Sans abonnement", "6 services"], cta="Publiez votre demande : scannez", ex="Exemple")
DEF[('elya', 18)] = dict(sub="Vous aussi, proposez vos services.<br><b>Annonce gratuite au lancement.</b>", chips=["Babysitting", "Cours", "Pet-sitting"], cta="Rejoignez nos intervenants : scannez", ex="Exemple")
CAP[('elya', 12)] = "Exemple d'annonce : « {hook} » Vous aussi, publiez votre demande sur Elya, sans abonnement. Vous choisissez qui vient chez vous. Scannez le code ou lien en bio. {tags}"
CAP[('elya', 18)] = "Exemple d'annonce : « {hook} » Vous aussi, proposez vos services sur Elya : annonce gratuite au lancement. Scannez le code ou lien en bio. {tags}"
for k in [('elya',12),('elya',18)]:
    for v in C[k]: v['tags'] = v['tags'].replace('#courspartculiers', '#coursparticuliers').replace('#aides', '#seniors')

import datetime
START = datetime.date(2026, 12, 4)
def post_d(p, h, day):
    v = post(p, h, day); d = START + datetime.timedelta(days=day)
    if p == 'squad' and d > datetime.date(2026, 12, 6) and 'Saint-Nicolas' in v['kick']:
        v['kick'] = 'Idée cadeau de Noël'; v['tags'] = '#CEB2027 #Noel'
        v['caption'] = CAP[(p, h)].format(hook=v['hook'], tags=v['tags'])
    v['date'] = d.isoformat(); return v
_pd = post_d
def post_d(p, h, day):
    v = _pd(p, h, day)
    if p == 'elya': v['url'] = 'ou lien en bio'
    return v
