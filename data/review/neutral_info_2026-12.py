"""Explanations shown before answering ("info") must not argue for one side. An argument of one side is moved to
"context" (shown after answering, with its author) or dropped. Purposes of a tax or system that define it may stay.
Safe to run again. Run after initiators_2026-12.py.
"""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "questions.json"
data = json.loads(p.read_text(encoding="utf-8"))
Q = {q["id"]: q for q in data["questions"]}


def rep(qid, field, lang, old, new):
    text = Q[qid][field][lang]
    if old not in text or (len(new) > len(old) and new in text):
        assert new.strip() in text, (qid, field, lang, old)
        return
    assert text.count(old) == 1, (qid, field, lang, old)
    Q[qid][field][lang] = text.replace(old, new)


def add(qid, et, en):
    for lang, s in (("et", et), ("en", en)):
        if s not in Q[qid]["context"][lang]:
            Q[qid]["context"][lang] += " " + s


def info(qid, et_old, et_new, en_old, en_new):
    rep(qid, "info", "et", et_old, et_new)
    rep(qid, "info", "en", en_old, en_new)


info("industry_energy", " soodustust, et nende tooted jääksid konkurentsivõimeliseks.", " soodustust.",
     " should get a discount to keep their products competitive.", " should get a discount.")
info("swedish_prisoners", " Valitsuse sõnul on eesmärk hoida vangla kasutuses, personal tööga ja saada riigile tulu.", "",
     " The government says the aim is to keep the prison in use and its staff employed and to earn revenue.", "")
info("close_border", " Põhjusena toodi julgeolekuolukord.", "", " It cited the security situation.", "")
add("close_border", "Põhjusena tõi valitsus julgeolekuolukorra.", "The government cited the security situation.")
info("landmines", "taganemiseks; põhjusena toodi halvenenud julgeolekuolukord.", "taganemiseks.",
     "to withdraw, citing the worsened security situation.", "to withdraw.")
add("landmines", "Põhjusena toodi halvenenud julgeolekuolukord.", "The reason given was the worsened security situation.")
info("renewables", " Tuuleparkide vastased toovad muu hulgas välja infraheli mõju.", "",
     " Opponents of wind farms point among other things to infrasound.", "")
info("surveillance_judge", " (eeluurimiskohtunik), et inimese õigused oleksid paremini kaitstud.", " (eeluurimiskohtunik).",
     " from the start, to better protect people's rights.", " from the start.")
rep("surveillance_judge", "context", "et", "eeluurimiskohtunikule, et paremini kaitsta põhiõigusi.",
    "eeluurimiskohtunikule; algatajate sõnul kaitseks see põhiõigusi paremini.")
rep("surveillance_judge", "context", "en", "to pre-trial judges, to better protect rights.",
    "to pre-trial judges; its authors said this would better protect fundamental rights.")
info("alcohol_excise", "; langetamise pooldajate sõnul suurendab see alkoholi ostmist Lätist (piirikaubandus).", " ja toob riigile maksutulu.",
     "; supporters of a cut say it pushes people to buy alcohol in Latvia (cross-border shopping).", " and brings the state tax revenue.")
rep("alcohol_excise", "context", "et", "kange alkoholi aktsiisi 25%.", "kange alkoholi aktsiisi 25%, et vähendada alkoholi ostmist Lätist.")
rep("alcohol_excise", "context", "en", "cider and spirits by 25%.", "cider and spirits by 25%, to reduce alcohol purchases in Latvia.")
info("municipal_reform", "ning ühinemise kord; eesmärk oli, et omavalitsused suudaksid pakkuda paremaid teenuseid ja täita oma ülesandeid iseseisvalt.",
     "ning ühinemise kord.", "and the merger procedure; the aim was for municipalities to provide better services and carry out their duties on their own.",
     "and the merger procedure.")
add("municipal_reform", "Valitsuse sõnul oli eesmärk, et omavalitsused suudaksid pakkuda paremaid teenuseid ja täita oma ülesandeid iseseisvalt.",
    "The government's stated aim was for municipalities to provide better services and carry out their duties on their own.")
info("un_migration_compact", " Raamistik rõhutab, et igal riigil on suveräänne õigus kujundada oma rändepoliitikat.", "",
     " The compact stresses that every state has the sovereign right to shape its own migration policy.", "")
info("double_mandate", "kaotati, et Riigikogu liikmed saaksid kaasa rääkida oma elukohajärgse omavalitsuse elu korraldamisel.", "kaotati.",
     "removed this restriction so that MPs could have a say in running the municipality where they live.", "removed this restriction.")
rep("double_mandate", "context", "et", "(16 poolt, 46 vastu) ei läinud läbi. EKRE",
    "(16 poolt, 46 vastu) ei läinud läbi. Komisjoni sõnul saaksid Riigikogu liikmed nii kaasa rääkida oma koduvalla või -linna asjades. EKRE")
rep("double_mandate", "context", "en", "(16 for, 46 against) failed. A 2024",
    "(16 for, 46 against) failed. The committee said MPs could then have a say in the affairs of their home municipality. A 2024")
info("taxfree_minwage", " (654 eurot kuus), et parandada madalapalgaliste toimetulekut ja suurendada motivatsiooni töötada.", " (654 eurot kuus).",
     " (€654 a month) to help low earners and make work more worthwhile.", " (€654 a month).")
rep("taxfree_minwage", "context", "et", "SDE fraktsiooni eelnõud aastatest 2021 ja 2022; mõlemad lükati tagasi.",
    "SDE fraktsiooni kolm eelnõu aastatest 2021–2022; kõik lükati tagasi. Algatajate sõnul parandaks see madalapalgaliste toimetulekut ja suurendaks motivatsiooni töötada.")
rep("taxfree_minwage", "context", "en", "Bills by the SDE faction in 2021 and 2022; both were rejected.",
    "Three bills by the SDE faction in 2021–2022; all were rejected. Their authors said this would help low earners and make work more worthwhile.")
info("sick_pay", " Pooldajate sõnul aitaks varasem hüvitamine, et haigena tööle ei mindaks.", "",
     " Supporters say paying sooner would stop people going to work sick.", "")
rep("sick_pay", "context", "et", "ainult esimene päev); mõlemad lükati tagasi.",
    "ainult esimene päev); mõlemad lükati tagasi. Sarnane Keskerakonna eelnõu lükati tagasi ka 2025. aastal. SDE sõnul aitaks varasem hüvitamine, et haigena tööle ei mindaks.")
rep("sick_pay", "context", "en", "only the first day); both were rejected.",
    "only the first day); both were rejected. A similar Centre Party bill was also rejected in 2025. SDE said paying sooner would keep people from going to work sick.")
info("party_member_privacy", "lõpetanud; algatajate sõnul võib erakondlik kuuluvus mõjutada inimese väljavaateid tööturul.", "lõpetanud.",
     "ended their publication; its authors argued that party membership can affect a person's job prospects.", "ended their publication.")
add("party_member_privacy", "Algatajate sõnul võib erakondlik kuuluvus mõjutada inimese väljavaateid tööturul.",
    "Its authors argued that party membership can affect a person's job prospects.")
info("pharmacy_reform", " Algatajate sõnul oleks muidu suletud 64% apteekidest ja ravimite kättesaadavus halvenenud.", "",
     " Its authors said that otherwise 64% of pharmacies would close and access to medicines would suffer.", "")
add("pharmacy_reform", "Algatajate sõnul oleks muidu suletud 64% apteekidest ja ravimite kättesaadavus halvenenud.",
    "Its authors said that otherwise 64% of pharmacies would close and access to medicines would suffer.")
info("local_lists", "ainult erakondadele; algatajate sõnul tagaks see poliitilise vastutuse kohalikus võimus.", "ainult erakondadele.",
     "only parties field lists; its authors said this would ensure political accountability in local government.", "only parties field lists.")
add("local_lists", "Algatajate sõnul tagaks see poliitilise vastutuse kohalikus võimus.",
    "The authors said this would ensure political accountability in local government.")
info("candidate_language", "juhtimisega seotud töökohtadel; algatajate sõnul on see vajalik, et osaleda volikogu istungitel ja komisjonides.",
     "juhtimisega seotud töökohtadel.", "for management jobs; its authors said this is needed to take part in council sessions and committees.", "for management jobs.")
add("candidate_language", "Algatajate sõnul on see vajalik, et osaleda volikogu istungitel ja komisjonides.",
    "Its authors said this is needed to take part in council sessions and committees.")
info("reservist_guns", " alaliselt kodus, et olla kiiremini valmis.", " alaliselt kodus.", " at home to be ready faster.", " at home.")
info("border_control", "Eesti peaks ebaseadusliku rände tõkestamiseks ajutiselt", "Eesti peaks ajutiselt",
     "whether, to stop illegal migration, Estonia", "whether Estonia")
add("border_control", "Algatajate sõnul oli eesmärk tõkestada ebaseaduslikku rännet.", "Its authors said the aim was to stop illegal migration.")
info("alcohol_ads", "piiratakse rahvatervise kaitseks, näiteks", "piiratakse, näiteks",
     "are restricted to protect public health, e.g.", "are restricted, e.g.")
add("alcohol_ads", "Valitsuse sõnul oli eesmärk kaitsta rahvatervist.", "The government's stated aim was to protect public health.")
info("campaign_cap", "kuidas vähendada raha mõju ja raiskamist valimistel, sealhulgas seada ülempiir valimiskuludele",
     "kuidas vähendada raha mõju valimistel, sealhulgas seada ülempiir valimiskuludele", "the influence of money and waste in elections", "the influence of money in elections")
# Venice Commission urgent opinion CDL-AD(2024)020: registration, reporting and disclosure for foreign-funded NGOs and media
info("georgia", "„välismõju läbipaistvuse seaduse“, mida kritiseeriti Venemaa välisagentide seadusega sarnasuse pärast.",
     "„välismõju läbipaistvuse seaduse“. See kohustab välisrahastust saavaid vabaühendusi ja meediaväljaandeid end registreerima, aru andma ja rahastust avalikustama.",
     "'foreign influence transparency law', criticised as similar to Russia's foreign agents law.",
     "'foreign influence transparency law'. It requires NGOs and media that receive foreign funding to register, report and disclose it.")
add("georgia", "Avalduse algatajate sõnul oli seadus ajendatud Venemaa välisagentide seadusest.",
    "The statement's authors said the law was modelled on Russia's foreign agents law.")
# the "what agreeing means" line is also read before answering
for qid, lang, text in (
    ("reservist_guns", "et", "Kõik reservväelased hoiaksid relva ja laskemoona kodus."),
    ("reservist_guns", "en", "All reservists would keep their weapon and ammunition at home."),
    ("landmines", "et", "Eesti ei ole seotud jalaväemiinide keeluga ja võib neid kasutada."),
    ("landmines", "en", "Estonia is not bound by the ban on anti-personnel mines and may use them."),
):
    Q[qid]["means"]["yes"][lang] = text
p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("ok", len(Q))
