"""December 2026 fact check: explanations compared with the laws in force (scripts/law_text.py), the real status of
each bill (scripts/check_status.py) and the final law texts. Fixes rules that changed, laws that never took effect
and start dates, and adds on-topic votes found on the way. Safe to run again."""
import json
from pathlib import Path
p = Path(__file__).resolve().parents[2] / "data" / "questions.json"
R = json.loads(p.read_text(encoding="utf-8")); Q = {q["id"]: q for q in R["questions"]}


def rep(i, field, lang, old, new):
    text = Q[i][field][lang]
    if new in text:
        return
    assert text.count(old) == 1, (i, field, lang, old)
    Q[i][field][lang] = text.replace(old, new)


def add(i, field, et, en):
    for lang, s in (("et", et), ("en", en)):
        if s not in Q[i][field][lang]:
            Q[i][field][lang] = Q[i][field][lang].rstrip() + " " + s


def put(i, field, et, en):
    Q[i][field] = {"et": et, "en": en}


def means(i, yes=None, no=None):
    for k, v in (("yes", yes), ("no", no)):
        if v:
            Q[i]["means"][k] = {"et": v[0], "en": v[1]}


def vote(i, mark, typ, date, agree, note):
    if not any((b["mark"], b["type"], b["date"]) == (mark, typ, date) for b in Q[i]["ballots"]):
        Q[i]["ballots"].append({"mark": mark, "type": typ, "date": date, "agree": agree, "note": note})


# --- statements whose question itself was out of date ---
q = Q["close_border"]
q["et"], q["en"] = "Venemaa piiri ületuspunktid peaksid jääma suletuks.", "Border crossing points with Russia should stay closed."
q["variants"] = [{"et": "Venemaa piiril tuleks osa piiripunkte uuesti avada.", "en": "Some border crossing points with Russia should be reopened.", "flip": True}]
put("close_border", "info",
    "Valitsus sulges alates 1. detsembrist 2026 kõik viis maanteepiiripunkti Venemaaga: Narva-1, Narva-2, Koidula, Luhamaa ja Saatse. Põhjusena toodi julgeolekuolukord. Valitsus vaatab otsuse üle vähemalt iga kuue kuu tagant. Küsimus on selles, kas piiripunktid peaksid jääma suletuks.",
    "From 1 December 2026 the government closed all five road crossing points with Russia: Narva-1, Narva-2, Koidula, Luhamaa and Saatse. It cited the security situation. The government reviews the decision at least every six months. The question is whether the crossing points should stay closed.")
put("close_border", "context",
    "Isamaa tegi 2025. aastal kaks ettepanekut sulgeda Eesti ja Venemaa vaheline kontrolljoon; need ei läinud läbi. 2026. aasta novembris võttis Riigikogu samasuguse Isamaa ettepaneku vastu (37 poolt, 2 vastu); enamik Reformierakonna saadikuid ei hääletanud. Kaks päeva hiljem otsustas valitsus piiripunktid sulgeda.",
    "In 2025 Isamaa twice proposed closing the control line between Estonia and Russia; both proposals failed. In November 2026 the Riigikogu adopted a similar Isamaa proposal (37 to 2); most Reformierakond MPs did not vote. Two days later the government decided to close the crossing points.")
means("close_border", ("Kõik maanteepiiripunktid Venemaaga jäävad suletuks, nagu praegu.", "All road crossing points with Russia stay closed, as now."),
      ("Vähemalt osa piiripunkte avatakse uuesti.", "At least some crossing points are reopened."))
vote("close_border", 1012, "FIN", "2026-11-18", "for", "Ettepanek sulgeda kontrolljoon Venemaaga (vastu võetud)")

q = Q["tax_peace"]
q["et"], q["en"] = "Viimaste aastate käibemaksu ja tulumaksu tõusud tuleks tagasi pöörata.", "The VAT and income tax rises of recent years should be reversed."
q["variants"] = [{"et": "Viimaste aastate käibemaksu ja tulumaksu tõusud peaksid jääma kehtima.", "en": "The VAT and income tax rises of recent years should stay in place.", "flip": True}]
put("tax_peace", "info",
    "Käibemaks tõusis 20%-lt 22%-le (2024) ja 24%-le (juuli 2025), tulumaks 20%-lt 22%-le (2025). Kavandatud tulumaksu tõus 24%-le ja ettevõtete kasumimaks jäeti 2025. aastal ära enne, kui need kehtima hakkasid. Küsimus on selles, kas kehtivad tõusud tuleks tagasi pöörata.",
    "VAT rose from 20% to 22% (2024) and to 24% (July 2025), and income tax from 20% to 22% (2025). A planned income tax rise to 24% and a tax on company profits were cancelled in 2025 before they took effect. The question is whether the rises now in force should be reversed.")
means("tax_peace", ("Käibemaksu ja tulumaksu langetatakse tagasi.", "VAT and income tax are lowered again."), ("Praegused maksumäärad jäävad kehtima.", "The current tax rates stay in place."))

q = Q["mortgage_deduction"]
q["variants"] = [{"et": "Kodulaenu intressid ei peaks vähendama inimese tulumaksu.", "en": "Mortgage interest should not reduce a person's income tax.", "flip": True}]
put("mortgage_deduction", "info",
    "Varem sai eluasemelaenu intresse maksustatavast tulust maha arvata, mis vähendas kodulaenu võtnud inimeste tulumaksu. Alates 2024. aastast seda soodustust enam ei ole. Küsimus on selles, kas intresse peaks saama maha arvata.",
    "Mortgage interest used to be deductible from taxable income, which lowered income tax for people with a home loan. Since 2024 this tax break no longer exists. The question is whether interest should be deductible.")
put("mortgage_deduction", "context",
    "Vabariigi Valitsuse 2021. aasta eelnõu oleks soodustuse kaotanud; ettepanek see tagasi lükata (20 poolt, 42 vastu) ei läinud läbi, kuid seadusena eelnõu vastu ei võetud. Soodustus kaotati hiljem, alates 2024. aastast.",
    "A 2021 government bill would have abolished the tax break; a motion to reject it (20 for, 42 against) failed, but the bill was never adopted. The tax break was abolished later, from 2024.")
means("mortgage_deduction", None, ("Intressid tulumaksu ei vähenda, nagu praegu.", "Interest does not reduce income tax, as now."))

# --- laws that were passed but never took effect ---
put("oil_shale", "info",
    "Põlevkivi on Eestis kaevandatav maavara, mida kasutatakse elektri ja õli tootmiseks. Küsimus on selles, kas selle kaevandamist ja kasutamist energeetikas tuleks jätkata.",
    "Oil shale is a mineral mined in Estonia and used to produce electricity and oil. The question is whether mining it and using it for energy should continue.")
put("oil_shale", "context",
    "2024. aasta detsembris võttis Riigikogu vastu seaduse, mis oleks peatanud uute põlevkivi kaevanduslubade menetlemise kuni 2026. aastani (55 poolt, 21 vastu). President jättis selle välja kuulutamata, sest pidas seda ettevõtlusvabaduse ebaproportsionaalseks piiranguks, ja seadus ei jõustunud. Isamaa tegi 2023. aastal ettepaneku loobuda plaanist mitte avada uusi kaevandusi.",
    "In December 2024 the Riigikogu passed a law that would have paused new oil shale mining permits until 2026 (55 to 21). The President refused to promulgate it as a disproportionate limit on the freedom of enterprise, and it never took effect. In 2023 Isamaa proposed dropping the plan not to open new mines.")
for lang, old, new in (("et", "2023. aasta seaduse järgi ei tohi avalikult eksponeeritud monument toetada ega õigustada okupatsioonirežiimi ning riik saab sellised rajatised eemaldada.",
                        "2023. aastal vastu võetud seadus, mis oleks lubanud riigil okupatsioonirežiimi toetavad või õigustavad rajatised eemaldada, ei jõustunud, sest president jättis selle välja kuulutamata."),
                       ("en", "Under a 2023 law, publicly displayed monuments may not support or justify an occupation regime, and the state can remove such structures.",
                        "A law passed in 2023 that would have let the state remove structures supporting or justifying an occupation regime never took effect, because the President refused to promulgate it.")):
    rep("bronze_soldier", "info", lang, old, new)
put("bronze_soldier", "context",
    "EKRE tegi 2024. aastal ettepaneku võtta kogu Eestis maha kõik okupatsioonivõimude punamonumendid, sealhulgas Pronkssõdur; see ei läinud läbi. 2023. aastal võttis Riigikogu vastu valitsuse seaduse, mis oleks keelanud okupatsioonirežiimi toetavad või õigustavad monumendid avalikus ruumis (48 poolt, 10 vastu). President jättis selle ebaselguse tõttu välja kuulutamata ja seadus ei ole jõustunud.",
    "In 2024 EKRE proposed removing all Soviet occupation monuments across Estonia, including the Bronze Soldier; the proposal failed. In 2023 the Riigikogu passed a government law that would have banned monuments supporting or justifying an occupation regime from public space (48 to 10). The President refused to promulgate it because it was unclear, and it has not taken effect.")
rep("church_law", "info", "et", "2025. aasta seadusega keelati Eesti usuühendustel", "Alates juunist 2026 kehtiv seadus keelab Eesti usuühendustel")
rep("church_law", "info", "en", "A 2025 law bars Estonian", "A law in force since June 2026 bars Estonian")
rep("church_law", "context", "et", "2025. aasta seadusega keelati usuühendustel", "2025. aastal vastu võetud seadus keelab usuühendustel")
add("church_law", "context", "President jättis seaduse kahel korral välja kuulutamata; Riigikohus tunnistas selle põhiseadusega kooskõlas olevaks ja see kehtib alates 27. juunist 2026.",
    "The President twice declined to promulgate the law; the Supreme Court found it constitutional and it has been in force since 27 June 2026.")
add("renewables", "context", "President ei olnud seda 20. detsembri 2026 seisuga veel välja kuulutanud.", "As of 20 December 2026 the President had not yet promulgated it.")

# --- rules that changed ---
put("voting_rights", "info",
    "Varem said kohalikel valimistel hääletada ka Eestis püsivalt elavad teiste riikide (sh Venemaa) kodanikud ja kodakondsuseta inimesed. 2025. aasta põhiseaduse muudatusega kaotasid hääleõiguse kolmandate riikide kodanikud ja alates 1. märtsist 2026 ka kodakondsuseta inimesed. Nüüd saavad hääletada Eesti ja teiste ELi riikide kodanikud.",
    "Permanent residents who are citizens of other countries (including Russia) and stateless residents used to be able to vote in local elections. A 2025 constitutional amendment ended this for third-country citizens, and from 1 March 2026 also for stateless people. Now citizens of Estonia and other EU countries can vote.")
for lang, old, new in (("et", "2025. aasta põhiseaduse muudatusega on kohalikel valimistel hääleõigus Eesti, ELi ja NATO riikide kodanikel ning kodakondsuseta inimestel. Teiste riikide (sh Venemaa) kodanikud hääleõigust ei oma.",
                        "2025. aasta põhiseaduse muudatus (93 poolt, 7 vastu) kaotas kohalikel valimistel kolmandate riikide (sh Venemaa) kodanike hääleõiguse. Kodakondsuseta inimesed said hääletada veel 2025. aasta oktoobris."),
                       ("en", "Under the 2025 constitutional amendment, citizens of Estonia, EU and NATO countries and stateless residents can vote in local elections. Citizens of other countries, including Russia, cannot.",
                        "The 2025 constitutional amendment (93 to 7) ended voting rights in local elections for citizens of third countries, including Russia. Stateless residents could still vote in October 2025.")):
    rep("voting_rights", "context", lang, old, new)
put("security_tax", "context",
    "2024. aastal vastu võetud julgeolekumaks koosnes kolmest osast: 2% käibelt (käibemaksu tõus alates juulist 2025), 2% inimeste tulult ja 2% ettevõtete kasumilt. Kaks viimast kaotati 2025. aastal enne, kui need kehtima hakkasid, ja käibemaksu 24% määr muudeti tähtajatuks. Selle asemel kavandatud tulumaksu tõus 24%-le jäeti detsembris 2025 samuti ära.",
    "The security tax passed in 2024 had three parts: 2% on turnover (a VAT rise from July 2025), 2% on personal income and 2% on company profits. The last two were abolished in 2025 before they took effect, and the 24% VAT rate was made permanent. The income tax rise to 24% planned instead was also cancelled in December 2025.")
put("flat_allowance", "info",
    "Maksuvaba tulu on sissetuleku osa, millelt tulumaksu ei maksta. Varem kahanes see sissetuleku kasvades. Alates 2026. aastast on see kõigile ühesugune: 700 eurot kuus (vanaduspensioniealistel 776 eurot). Küsimus on selles, kas nii peaks jääma.",
    "The tax-free allowance is the part of income on which no income tax is paid. It used to shrink as income rose. Since 2026 it has been the same for everyone: €700 a month (€776 for people of old-age pension age). The question is whether it should stay that way.")
put("flat_allowance", "context",
    "Reformierakonna fraktsiooni 2020. aasta eelnõu oleks kehtestanud kõigile ühesuguse maksuvaba tulu (500 eurot kuus); ettepanek see tagasi lükata võeti vastu 53 poolt- ja 31 vastuhäälega.",
    "A 2020 bill by the Reform faction would have set the same tax-free allowance for everyone (€500 a month); a motion to reject it passed 53 to 31.")
means("flat_allowance", ("Maksuvaba tulu on kõigile ühesugune, nagu praegu.", "The tax-free allowance is the same for everyone, as now."))
put("language_fines", "info",
    "Keeleseadus nõuab eesti keele kasutamist näiteks teeninduses ja avalikus teabes. 2026. aasta juulist tõusid ettevõtete suurimad trahvid 1300–3200 eurolt 10 000–15 000 eurole. Inimese suurim trahv on sõltuvalt rikkumisest 1600–2400 eurot. Küsimus on selles, kas rikkumise trahvid peaksid olema suuremad.",
    "The Language Act requires Estonian to be used e.g. in customer service and public information. In July 2026 the maximum fines for companies rose from €1,300–3,200 to €10,000–15,000. The maximum for a person is €1,600–2,400 depending on the offence. The question is whether fines for breaking it should be higher.")
add("language_fines", "context", "Valitsuse eelnõu, mis tõstis ettevõtete trahve, võeti vastu juunis 2026 (59 poolt, 0 vastu).",
    "A government bill raising fines for companies was passed in June 2026 (59 to 0).")
vote("language_fines", 740, "FIN", "2026-06-17", "for", "Keeleseaduse muutmine: ettevõtete trahvide tõstmine")

# --- start dates and scope ---
put("consent_law", "info",
    "Nõusolekupõhise käsitluse järgi on karistatav seksuaaltegevus, millega teine inimene ei ole nõustunud. 2026. aastal vastu võetud seadus loeb vägistamiseks suguühte ilma teise inimese vaba ja väljendatud nõusolekuta; see kehtib alates 1. jaanuarist 2027. Varem eeldas vägistamine vägivalda või inimese abitu seisundi ärakasutamist.",
    "Under the consent-based approach, sexual activity the other person has not agreed to is punishable. A law adopted in 2026 defines rape as intercourse without the other person's free and expressed consent; it applies from 1 January 2027. Before that, rape required violence or taking advantage of a person's helpless state.")
put("speed_camera_signs", "info",
    "Alates augustist 2026 peab politsei panema teisaldatava kiiruskaamera ette märgi: asulas 150–300 meetrit ja väljaspool asulat 300–500 meetrit enne kaamerat. Ilma märgita mõõdetud tulemus ei kehti. Küsimus on selles, kas kiiruskaamera ees peaks alati olema hoiatusmärk.",
    "Since August 2026 police must place a sign before a portable speed camera: 150–300 metres ahead in built-up areas and 300–500 metres elsewhere. A measurement made without the sign is invalid. The question is whether there should always be a warning sign before a speed camera.")
put("speed_camera_signs", "context",
    "2026. aasta seadusega muudeti kohustuslikuks märk teisaldatava automaatse kiiruskaamera ees, et kiirust ei mõõdetaks varjatult.",
    "A 2026 law made a sign mandatory before portable automatic speed cameras, so that speed is not measured covertly.")
put("school_vaccination", "info",
    "Praegu on lapse vaktsineerimiseks koolis vaja vanema kirjalikku nõusolekut. 2026. aastal vastu võetud seaduse järgi võib lapse alates 1. juulist 2027 vaktsineerida, kui vanemat on teavitatud ja ta ei ole kirjalikult keeldunud. Küsimus on selles, kas nii on õige.",
    "At present a parent's written consent is needed to vaccinate a child at school. Under a law adopted in 2026, from 1 July 2027 a child may be vaccinated if the parent has been informed and has not refused in writing. The question is whether this is right.")
for lang, old, new in (("et", "Sama seadus kaotas toitlustustöötajate tervisetõendi nõude ja sätestas", "Muudatus kehtib alates 1. juulist 2027. Sama seadus kaotab 2028. aastast toitlustustöötajate tervisetõendi nõude ja sätestab"),
                       ("en", "The same law dropped health certificates for food workers and limited strict", "The change applies from 1 July 2027. From 2028 the same law drops health certificates for food workers and limits strict")):
    rep("school_vaccination", "context", lang, old, new)
means("school_vaccination", None, ("Vanem peab andma kirjaliku nõusoleku, nagu praegu.", "Parents must give written consent, as now."))
rep("foreign_labour", "info", "et", "on kehtinud aastane piirarv ja töötukassa loa nõue.", "kehtib aastane piirarv ja töötukassa loa nõue. Alates 1. jaanuarist 2027 ei kehti need valitsuse määratud tööjõupuudusega aladel, kus on eraldi aastane ülempiir.")
rep("foreign_labour", "info", "en", "has been subject to an annual quota and a jobcentre permit.", "is subject to an annual quota and a jobcentre permit. From 1 January 2027 these do not apply in shortage sectors named by the government, which have a separate annual cap.")
rep("foreign_labour", "context", "et", "2026. aastal ei kohaldata tööjõupuudusega aladel enam", "2026. aastal vastu võetud seaduse järgi ei kohaldata tööjõupuudusega aladel alates 1. jaanuarist 2027")
rep("foreign_labour", "context", "en", "From 2026 shortage sectors are exempt", "Under a law adopted in 2026, from 1 January 2027 shortage sectors are exempt")
rep("citizenship_birth", "info", "et", "2026. aastal vastu võetud seaduse järgi saab", "Alates 1. jaanuarist 2027 saab")
rep("citizenship_birth", "info", "en", "Under a law adopted in 2026, a stateless child born in Estonia gets", "From 1 January 2027 a stateless child born in Estonia gets")
rep("citizenship_birth", "context", "et", "saaks kodakondsuseta laps kodakondsuse,", "saab kodakondsuseta laps kodakondsuse,")
rep("citizenship_birth", "context", "en", "a stateless child would get citizenship", "a stateless child gets citizenship")
rep("nuclear", "info", "et", "2026. aastal loodi seadus, mis võimaldab", "2026. aastal võeti vastu seadus (kehtib alates 1. jaanuarist 2027), mis võimaldab")
rep("nuclear", "info", "en", "A 2026 law makes it possible", "A law adopted in 2026 (in force from 1 January 2027) makes it possible")
put("dog_chain", "info",
    "2026. aastal vastu võetud seadus keelab alates 1. jaanuarist 2027 koera ketis pidada. Ajutiselt võib koera ketti panna näiteks turvalisuse tõttu või üritusel. Varem ketis peetud koera, kes võib lahti lastuna olla ohtlik, võib ketis pidada kuni 2032. aasta alguseni.",
    "A law adopted in 2026 bans keeping dogs on a chain from 1 January 2027. A dog may be chained temporarily, e.g. for safety or at an event. Dogs that have lived on a chain and could be dangerous if let loose may be kept on one until the start of 2032.")
rep("pet_chip", "info", "et", "2026. aastal vastu võetud seadus muudab koerte", "2026. aastal vastu võetud seadus muudab alates 1. juunist 2027 koerte")
rep("pet_chip", "info", "en", "A law adopted in 2026 makes it mandatory to microchip", "A law adopted in 2026 makes it mandatory from 1 June 2027 to microchip")
add("tax_bank_data", "info", "Üldjuhul peab amet enne pöörduma maksumaksja enda poole. Seadus kehtib alates 1. detsembrist 2026.",
    "As a rule, the authority must ask the taxpayer first. The law has been in force since 1 December 2026.")
rep("surveillance_judge", "info", "et", "Praegu annab selleks loa prokurör.", "Praegu annab selleks loa prokurör; kui teatamata jätmine kestab üle aasta, otsustab kohtunik.")
rep("surveillance_judge", "info", "en", "At present a prosecutor authorises that.", "At present a prosecutor authorises that; if it lasts more than a year, a judge decides.")
rep("surveillance_judge", "info", "et", "kas loa peaks andma hoopis kohtunik", "kas loa peaks algusest peale andma kohtunik")
rep("surveillance_judge", "info", "en", "should authorise it instead,", "should authorise it from the start,")

# --- what applies now ---
put("sick_pay", "info",
    "Haigushüvitis on raha, mida haige töötaja saab palga asemel. Praegu ei saa esimese kolme haiguspäeva eest midagi, 4.–8. päeva eest maksab tööandja ja alates 9. päevast Tervisekassa 70% palgast. Vahepeal kehtinud ajutise korra järgi jäi hüvitiseta ainult esimene päev. Pooldajate sõnul aitaks varasem hüvitamine, et haigena tööle ei mindaks.",
    "Sick pay is money a sick worker receives instead of wages. At present nothing is paid for the first three days of illness, the employer pays for days 4–8 and the Health Insurance Fund pays 70% of wages from day 9. Under earlier temporary rules only the first day went unpaid. Supporters say paying sooner would stop people going to work sick.")
add("citizenship_language", "info", "Praegu nõutakse B1-taset.", "The current requirement is B1.")
add("bike_helmet", "info", "Praegu on kiiver kohustuslik alla 16-aastastele.", "At present helmets are mandatory for under-16s.")
rep("dual_citizenship", "info", "et", "täisealiseks saades ühest neist loobuma.", "kolme aasta jooksul pärast 18-aastaseks saamist ühest neist loobuma.")
rep("dual_citizenship", "info", "en", "must give one of them up after coming of age.", "must give one of them up within three years of turning 18.")
add("party_finance", "info", "2026. aastal võeti vastu teine seadus, mis laiendas ERJK uurimisõigusi.", "In 2026 a different law was adopted that extended the committee's investigative powers.")
add("alcohol_excise", "context", "Alates 1. jaanuarist 2027 on alkoholiaktsiis veel 5% kõrgem.", "From 1 January 2027 alcohol excise is a further 5% higher.")

# --- on-topic votes found during the check ---
vote("taxi_language", 964, "REJ", "2026-11-12", "against", "Taksojuhtide keelenõude eelnõu tagasilükkamine (2026)")
add("taxi_language", "context", "Novembris 2026 lükati tagasi veel üks Isamaa eelnõu (36 poolt, 9 vastu).", "Another Isamaa bill was rejected in November 2026 (36 for rejecting, 9 against).")
vote("defence_inquiry", 985, "REJ", "2026-09-23", "against", "Uurimiskomisjoni moodustamise eelnõu tagasilükkamine (september 2026)")
add("defence_inquiry", "context", "Esimene samasugune SDE eelnõu lükati tagasi septembris 2026 (48 poolt, 41 vastu).", "A first similar SDE draft was rejected in September 2026 (48 for rejecting, 41 against).")
vote("mp_pay_attendance", 943, "REJ", "2026-10-15", "against", "Riigikogu liikmete palga sidumine osalemisega, eelnõu tagasilükkamine (2026)")
vote("energy_compensation", 1021, "REJ", "2026-11-19", "against", "Maagaasi käibemaksu ajutise langetamise eelnõu tagasilükkamine (2026)")
add("energy_compensation", "context", "Novembris 2026 lükati tagasi Isamaa eelnõu langetada maagaasi käibemaks ajutiselt 13%-le (37 poolt, 6 vastu).",
    "In November 2026 an Isamaa bill to cut VAT on natural gas temporarily to 13% was rejected (37 for rejecting, 6 against).")

# --- second pass over older statements ---
q = Q["border_fence"]
q["et"], q["en"] = "Kagu-Eesti piiril Venemaaga peaks olema füüsiline tõke (nt tara), et takistada ebaseaduslikku rännet.", "There should be a physical barrier (e.g. a fence) on the south-eastern border with Russia to stop illegal migration."
q["variants"] = [{"et": "Kagu-Eesti piiril Venemaaga ei ole füüsilist tõket vaja, piisab seirest.", "en": "No physical barrier is needed on the south-eastern border with Russia; surveillance is enough.", "flip": True}]
put("border_fence", "info",
    "Eesti piir Venemaaga (ajutine kontrolljoon) on ühtlasi ELi välispiir. 2021. aastal, kui Valgevene kaudu saabus Leetu, Lätti ja Poolasse palju ebaseaduslikke sisserändajaid, tehti Riigikogus ettepanek ehitada Kagu-Eestisse kiirkorras füüsiline tõke. Piiri väljaehitamine lõpetati 2026. aasta detsembris: osas lõikudes on tara, osas seiremastid. Küsimus on selles, kas tõke on vajalik.",
    "Estonia's border with Russia (the temporary control line) is also the EU's external border. In 2021, when many illegal migrants reached Lithuania, Latvia and Poland through Belarus, a proposal was made in the Riigikogu to build a physical barrier in south-eastern Estonia quickly. Building up the border was completed in December 2026: some sections have a fence, others surveillance masts. The question is whether a barrier is needed.")
means("border_fence", ("Kagu-Eesti piiril on füüsiline tõke, näiteks tara.", "There is a physical barrier, such as a fence, on the south-eastern border."),
      ("Füüsilist tõket ei ole vaja.", "No physical barrier is needed."))
q = Q["citizenship_crime"]
q["et"], q["en"] = "Korduvalt tahtlike kuritegude eest karistatud inimesele ei tohiks Eesti kodakondsust anda ka erandina.", "People convicted of intentional crimes more than once should not get Estonian citizenship, even as an exception."
put("citizenship_crime", "info",
    "Praegu ei anta kodakondsust inimesele, keda on korduvalt karistatud tahtlike kuritegude eest. Kui karistus on kustunud, võib valitsus siiski teha erandi, arvestades kuriteo asjaolusid ja inimest ennast. Küsimus on selles, kas erandi võimalus tuleks kaotada.",
    "At present citizenship is not given to a person convicted of intentional crimes more than once. Once the conviction has been expunged, the government may still make an exception, considering the circumstances and the person. The question is whether exceptions should be ruled out.")
means("citizenship_crime", ("Korduvalt karistatud inimene ei saa kodakondsust ka siis, kui karistus on kustunud.", "A repeat offender cannot get citizenship even after the conviction is expunged."),
      ("Valitsus võib teha erandi, nagu praegu.", "The government may make an exception, as now."))
rep("citizenship_crime", "context", "et", "oleks keelanud kodakondsuse andmise ja taastamise inimestele, keda on korduvalt karistatud tahtlike kuritegude eest.", "oleks kaotanud võimaluse anda kodakondsus erandina inimesele, keda on korduvalt karistatud tahtlike kuritegude eest.")
rep("citizenship_crime", "context", "en", "would have barred granting or restoring citizenship to people repeatedly convicted of intentional crimes.", "would have ended the possibility of granting citizenship as an exception to people repeatedly convicted of intentional crimes.")
q["variants"] = [{"et": "Valitsus peaks saama erandina anda kodakondsuse ka korduvalt kuritegude eest karistatud inimesele, kui karistus on kustunud.", "en": "The government should be able to grant citizenship as an exception to a repeat offender whose conviction has been expunged.", "flip": True}]
add("revoke_citizenship", "info", "Praegu võib valitsus kodakondsuse ära võtta näiteks riigireetmise eest süüdi mõistetud inimeselt; sünnijärgselt kodanikult ei saa kodakondsust ära võtta.",
    "At present the government may revoke the citizenship of, for example, a person convicted of treason; citizenship acquired by birth cannot be revoked.")
add("taxfree_minwage", "info", "Alates 2026. aastast on maksuvaba tulu 700 eurot kuus.", "Since 2026 the tax-free allowance has been €700 a month.")

# --- second pass: start dates and conditions of older background facts ---
rep("higher_fines", "info", "et", "2024. aastal tõsteti trahviühik 4 eurolt 8 eurole.", "2025. aasta algusest on trahviühik 8 eurot (varem 4 eurot).")
rep("higher_fines", "info", "en", "In 2024 the fine unit was raised from €4 to €8.", "Since the start of 2025 the fine unit has been €8 (previously €4).")
rep("higher_fines", "context", "et", "2024. aastal kahekordistati trahviühik 4 eurolt 8 eurole, mis tõstis rahatrahve.", "2024. aasta seadusega kahekordistati trahviühik 4 eurolt 8 eurole alates 2025. aastast, mis tõstis rahatrahve.")
rep("higher_fines", "context", "en", "In 2024 the fine unit was doubled from €4 to €8, raising fines.", "A 2024 law doubled the fine unit from €4 to €8 from 2025, raising fines.")
rep("family_benefits", "info", "et", "2023. aastal toetust vähendati (", "2024. aasta algusest toetust vähendati (")
rep("family_benefits", "info", "en", "In 2023 it was cut (to", "From the start of 2024 it was cut (to")
rep("industry_energy", "context", "et", "maksavad ettevõtted, kelle elektritarbimine ületab 1 GWh aastas (umbes 80 ettevõtet), taastuvenergia tasu",
    "maksavad suured tööstustarbijad (üle 1 GWh aastas) sektorites, kus on oht, et tootmine kolib välismaale (umbes 80 ettevõtet), teatud tingimustel taastuvenergia tasu")
rep("industry_energy", "context", "en", "lets companies using over 1 GWh of electricity a year (about 80 firms) pay",
    "lets large industrial users (over 1 GWh a year) in sectors where production might move abroad (about 80 firms) pay, under certain conditions,")

p.write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("ok", len(Q))
