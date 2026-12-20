"""December 2026 wording review: statements must not argue for one side ("... so that energy is cheaper") while the
opposite wording has no argument, and an opposite wording must be a true opposite. Reasons stay in `info`.
Safe to run again."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "data" / "questions.json"
R = json.loads(p.read_text(encoding="utf-8")); Q = {q["id"]: q for q in R["questions"]}


def main(i, et, en):
    Q[i]["et"], Q[i]["en"] = et, en


def flip(i, et, en):
    assert len(Q[i]["variants"]) == 1, i
    Q[i]["variants"] = [{"et": et, "en": en, "flip": True}]


def means(i, side, et, en):
    Q[i]["means"][side] = {"et": et, "en": en}


main("vat_hike", "Käibemaksu tõstmine 20%-lt 22%-le oli õige samm.", "Raising VAT from 20% to 22% was the right move.")

main("fuel_excise", "Kütuseaktsiisi tuleks langetada.", "Fuel excise duty should be cut.")
flip("fuel_excise", "Kütuseaktsiisi ei peaks langetama.", "Fuel excise duty should not be cut.")
means("fuel_excise", "yes", "Kütuseaktsiis on madalam.", "Fuel excise is lower.")

main("alcohol_excise", "Alkoholiaktsiisi tuleks langetada.", "Alcohol excise duty should be cut.")
flip("alcohol_excise", "Alkoholiaktsiisi ei peaks langetama.", "Alcohol excise duty should not be cut.")
means("alcohol_excise", "yes", "Alkoholiaktsiis on madalam.", "Alcohol excise is lower.")

main("industry_energy", "Suurtele energiamahukatele ettevõtetele tuleks taastuvenergia tasu vähendada.",
     "Large energy-intensive companies should pay a reduced renewable energy fee.")

main("polluter_pays", "Saastetasud ja veoautode teekasutustasu peaksid tõusma.", "Pollution charges and truck road tolls should rise.")
means("polluter_pays", "yes", "Saastetasud ja veokite teekasutustasu tõusevad.", "Pollution charges and truck tolls rise.")

main("ets_reform", "ELi süsteemi, kus ettevõtted maksavad oma CO2 heite eest (heitkogustega kauplemine ehk ETS), tuleks leevendada.",
     "The EU system where companies pay for their CO2 emissions (emissions trading, ETS) should be loosened.")
means("ets_reform", "yes", "ELi CO2 hinnastamist leevendatakse.", "EU CO2 pricing is loosened.")

main("border_fence", "Kagu-Eesti piiril Venemaaga peaks olema füüsiline tõke (nt tara).",
     "There should be a physical barrier (e.g. a fence) on the south-eastern border with Russia.")

main("biometric_db", "Riik peaks koondama inimeste biomeetrilised andmed ühte keskandmebaasi.",
     "The state should gather people's biometric data into one central database.")

main("list_quota", "Erakondade valimisnimekirjades peaksid naised ja mehed olema kohustuslikult vaheldumisi.",
     "Women and men should be required to alternate on party election lists.")

main("training_grounds", "Valitsus peaks saama Kaitseväe harjutusvälju kiirkorras laiendada ka ilma tavapärase planeerimismenetluseta.",
     "The government should be able to expand military training grounds quickly, even without the usual planning procedure.")
means("training_grounds", "yes", "Harjutusvälju saab laiendada kiirkorras, ilma tavapärase planeerimiseta.",
      "Training grounds can be expanded quickly, without the usual planning.")

main("drunk_driving", "Korduvalt joobes juhtimise eest peaks olema kohustuslik vangistus.",
     "Repeat drunk driving should carry mandatory imprisonment.")
flip("drunk_driving", "Korduvalt joobes juhtimise eest ei peaks vangistus olema kohustuslik.",
     "Imprisonment should not be mandatory for repeat drunk driving.")

flip("defence_spending", "Kaitsekulud peaksid kasvama tavapäraste eelarve tasakaalu reeglite piires, ilma eranditeta.",
     "Defence spending should grow within the normal budget balance rules, without exceptions.")

# opposites that were not true opposites, or were loaded
flip("candidate_language", "Kohalikel valimistel kandideerijatelt ei peaks nõudma eesti keele oskust kõrgel (C1) tasemel.",
     "Candidates in local elections should not be required to speak Estonian at an advanced (C1) level.")
means("candidate_language", "no", "C1-taseme nõuet kandideerijatele ei kehtestata.", "No C1 requirement is set for candidates.")
flip("eu_solidarity", "Eesti ei peaks osalema ELi ühistes rahalistes kriisimeetmetes, mis toovad Eestile rahalisi kohustusi "
     "(nt teise euroala riigi abiprogramm või ELi ühislaen).",
     "Estonia should not take part in joint EU financial crisis measures that create financial obligations for Estonia "
     "(e.g. a rescue programme for another euro-area country or joint EU borrowing).")
means("eu_solidarity", "yes", "Eesti osaleb ELi ühistes abiprogrammides ja ühislaenudes.",
      "Estonia takes part in joint EU aid programmes and joint borrowing.")
means("ukraine_support", "no", "Eesti ei peaks Ukrainat rahaliselt toetama, kui see koormab Eesti eelarvet.",
      "Estonia should not support Ukraine financially when it costs the Estonian budget.")
means("citizenship_language", "no", "Piisab B1-tasemest, nagu praegu.", "B1 level is enough, as now.")

# true opposites for statements that only had a rephrased second wording, so agreeing with everything favours no party.
# consent_law keeps two wordings in the same direction: an opposite would misstate the law or be offensive to agree with.
for i, et, en in [
    ("bank_tax", "Pankadele ei peaks kehtestama ajutist lisamaksu.", "Banks should not face a temporary extra tax."),
    ("cut_spending", "Riik ei peaks juba jooksva aasta eelarves riigiasutuste kulusid 300 miljoni euro võrra kärpima.",
     "The state should not cut state agencies' running costs by €300 million already in the current year's budget."),
    ("hate_speech", "Vaenu õhutamise eest ei peaks karistama senisest rangemalt.", "Incitement to hatred should not be punished more strictly than now."),
    ("surrogacy_ban", "Asendusemaduse kasutamist välismaal ei peaks Eesti seadus keelama.", "Estonian law should not ban the use of surrogacy abroad."),
    ("church_law", "Riik ei peaks saama nõuda, et Eesti kirikud katkestaksid sidemed Moskva patriarhaadiga.",
     "The state should not be able to require Estonian churches to cut ties with the Moscow Patriarchate."),
    ("revoke_citizenship", "Venemaa agressioonisõja avaliku toetamise eest ei tohiks saada ära võtta Eesti kodakondsust ja elamisluba.",
     "It should not be possible to take away Estonian citizenship and residence permits for publicly supporting Russia's war of aggression."),
    ("ukraine_support", "Eesti ei peaks Ukrainat rahaliselt toetama, kui see koormab Eesti eelarvet.",
     "Estonia should not support Ukraine financially when it costs the Estonian budget."),
    ("reservist_guns", "Reservväelased ei peaks hoidma relva ja laskemoona kodus.", "Reservists should not keep their weapon and ammunition at home."),
    ("citizenship_language", "Eesti kodakondsuse saamiseks peaks piisama eesti keele oskusest B1-tasemel, nagu praegu.",
     "Estonian at B1 level should be enough to get Estonian citizenship, as now."),
    ("citizenship_birth", "Eestis sündinud lastele ei peaks Eesti kodakondsuse saamist lihtsamaks tegema.",
     "Getting Estonian citizenship should not be made easier for children born in Estonia."),
    ("taxi_language", "Takso- ja kullerijuhtidelt ei peaks nõudma eesti keele oskust.", "Taxi and delivery drivers should not be required to speak Estonian."),
    ("language_fines", "Keeleseaduse rikkumise trahvid võivad jääda samaks.", "Fines for breaking the Language Act may stay as they are."),
    ("nuclear", "Eesti ei peaks tuumajaama rajama.", "Estonia should not build a nuclear power plant."),
    ("climate_law", "Eesti ei peaks seadma siduvaid eesmärke kasvuhoonegaaside heite vähendamiseks.",
     "Estonia should not set binding targets for cutting greenhouse gas emissions."),
    ("voting_age_16", "Valimisiga 16 peaks kehtima ainult kohalikel valimistel.",
     "A voting age of 16 should apply only in local elections."),
    ("estonian_schools", "Osa koole ja lasteaedu võiks õpetada ka muus keeles kui eesti keeles.",
     "Some schools and kindergartens could also teach in a language other than Estonian."),
    ("dual_citizenship", "Ka sünnijärgne Eesti kodanik peaks täisealiseks saades valima ühe kodakondsuse.",
     "Estonian citizens by birth should also have to choose one citizenship when they come of age."),
    ("cohabitation", "Samasoolistel paaridel ei peaks olema võimalik oma kooselu seaduslikult registreerida.",
     "Same-sex couples should not be able to register their partnership legally."),
    ("citizens_initiative", "Rahval ei peaks olema õigust allkirjade kogumisega ise seaduseelnõu algatada.",
     "The public should not have the right to initiate a bill themselves by collecting signatures."),
    ("landmines", "Eesti peaks järgima rahvusvahelist jalaväemiinide keeldu (Ottawa konventsiooni).",
     "Estonia should follow the international ban on anti-personnel mines (the Ottawa Convention)."),
    ("rideshare", "Taksoturgu ei peaks avama lihtsamate nõuetega äpipõhisele sõidujagamisele.",
     "The taxi market should not be opened to app-based ride-sharing with simpler requirements."),
    ("equal_treatment", "Seadus ei pea kaitsma kõiki inimrühmi diskrimineerimise eest ühtmoodi.",
     "The law does not have to protect all groups of people from discrimination in the same way."),
    ("taxfree_minwage", "Maksuvaba tulu ei peaks tõstma alampalga suuruseks.", "The tax-free allowance should not be raised to the level of the minimum wage."),
    ("sick_pay", "Haiguse esimeste päevade eest ei peaks hüvitist maksma.", "The first days of illness should not be covered by sick pay."),
    ("party_finance", "Erakondade rahastamise järelevalvet ei ole vaja tugevdada.", "Oversight of party financing does not need to be strengthened."),
    ("pension_increase", "Pensionid peaksid tõusma ainult tavapärase indekseerimise järgi.", "Pensions should rise only by regular indexation."),
]:
    flip(i, et, en)

# loaded names
main("georgia", "Eesti peaks Gruusia valitsuse samme avalikult hukka mõistma.", "Estonia should publicly condemn the Georgian government's steps.")
main("bank_tax", "Pankadele tuleks kehtestada ajutine lisamaks.", "Banks should face a temporary extra tax.")

p.write_text(json.dumps(R, ensure_ascii=False, indent=1) + ("\n" if p.read_bytes().endswith(b"\n") else ""), encoding="utf-8", newline="\n")
