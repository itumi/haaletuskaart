"""December 2026 review: votes of 1 Oct - 17 Dec 2026 (summaries in cand_*_2026-12.txt).
Adds votes to existing statements, corrects facts that changed, and writes batch_2026-12.json."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
p = ROOT / "data" / "questions.json"
R = json.loads(p.read_text(encoding="utf-8")); Q = {q["id"]: q for q in R["questions"]}

ADD = {
 "voting_age_16": [(414, "FIN", "2026-10-14", "for", "Valimisea langetamine 16-le Euroopa Parlamendi valimistel")],
 "direct_president": [(872, "REJ", "2026-10-14", "against", "Presidendi otsevalimise põhiseaduse muudatuse tagasilükkamine (2026)")],
 "citizenship_birth": [(932, "FIN", "2026-11-11", "for", "Kodakondsus Eestis sündinud kodakondsuseta lastele (2026)")],
 "car_tax": [(982, "REJ", "2026-11-12", "for", "Automaksu ja registreerimistasu kaotamise eelnõu tagasilükkamine (november 2026)")],
 "food_vat": [(1011, "REJ", "2026-11-19", "against", "Toidu käibemaksu 9%-le langetamise eelnõu tagasilükkamine (2026)")],
 "fuel_excise": [(1017, "REJ", "2026-11-19", "against", "Kütuse aktsiisi ja käibemaksu langetamise eelnõu tagasilükkamine (2026)"),
                 (1029, "REJ", "2026-11-25", "against", "Diislikütuse aktsiisi ajutise langetamise eelnõu tagasilükkamine (november 2026)"),
                 (1020, "REJ", "2026-12-09", "against", "Diislikütuse aktsiisi ajutise langetamise eelnõu tagasilükkamine (detsember 2026)")],
 "child_benefit": [(959, "REJ", "2026-10-21", "against", "Sünnitoetuse ja lapsendamistoetuse tõstmise eelnõu tagasilükkamine (2026)")],
 "renewables": [(698, "FIN", "2026-12-16", "for", "Tuule- ja päikeseparkide rajamise lihtsustamine kaevandusaladel")],
}
for i, bs in ADD.items():
    have = {(b["mark"], b["type"], b["date"]) for b in Q[i]["ballots"]}
    for m, t, d, a, n in bs:
        if (m, t, d) not in have:
            Q[i]["ballots"].append({"mark": m, "type": t, "date": d, "agree": a, "note": n})

q = Q["voting_age_16"]
q["info"] = {"et": "Kohalikel valimistel saab Eestis hääletada alates 16. eluaastast (põhiseaduse muudatus 2015). 2026. aastal võeti vastu seadus, mis langetas valimisea 16-le ka Euroopa Parlamendi valimistel. Riigikogu valimistel on valimisiga 18.",
             "en": "In local elections Estonians can vote from the age of 16 (constitutional amendment of 2015). A law adopted in 2026 lowered the voting age to 16 for European Parliament elections too. In Riigikogu elections the voting age is 18."}
q["context"] = {"et": "2015. aastal muudeti põhiseadust nii, et kohalikel valimistel saab hääletada 16-aastaselt. 2024. aastal algatatud eelnõu langetada valimisiga 16-le ka Euroopa Parlamendi valimistel võeti vastu oktoobris 2026 (59 poolt, 28 vastu).",
                "en": "In 2015 the constitution was amended so that people can vote in local elections at 16. A bill initiated in 2024 to lower the voting age to 16 for European Parliament elections was passed in October 2026 (59 for, 28 against)."}
q["means"]["no"] = {"et": "Valimisiga 16 peaks kehtima ainult kohalikel valimistel.", "en": "A voting age of 16 should apply only in local elections."}

q = Q["citizenship_birth"]
q["info"] = {"et": "2020. aastal lihtsustati kodakondsuse saamist Eestis sündinud alaealistele, kelle vanemad või vanavanemad elasid Eestis enne taasiseseisvumist. 2026. aastal vastu võetud seaduse järgi saab Eestis sündinud kodakondsuseta laps Eesti kodakondsuse, kui üks kodakondsuseta vanem on elanud Eestis seaduslikult vähemalt viis aastat ja teine elab siin elamisloa alusel. Küsimus on selles, kas Eestis sündinud ja siin elavatel lastel peaks olema kodakondsust lihtsam saada.",
             "en": "In 2020 citizenship was made easier to obtain for minors born in Estonia whose parents or grandparents lived here before independence was restored. Under a law adopted in 2026, a stateless child born in Estonia gets Estonian citizenship if one stateless parent has lived here legally for at least five years and the other lives here on a residence permit. The question is whether children born and living in Estonia should be able to get citizenship more easily."}
q["context"]["et"] = q["context"]["et"].replace("Isamaa ja EKRE ettepanek see tagasi lükata ei läinud läbi.", "Isamaa ja EKRE ettepanek see tagasi lükata ei läinud läbi ja seadus võeti vastu novembris 2026 (60 poolt, 15 vastu). Sama seadus täpsustas ka kodakondsuse taotlemise ja äravõtmise tingimusi.")
assert "novembris 2026" in q["context"]["et"]
q["context"]["en"] = q["context"]["en"].rstrip() + " The law was passed in November 2026 (60 for, 15 against). It also clarified the conditions for applying for and losing citizenship."

def ctx(i, et, en):
    if et not in Q[i]["context"]["et"]:
        Q[i]["context"]["et"] += " " + et; Q[i]["context"]["en"] += " " + en
ctx("direct_president", "2026. aastal lükati tagasi ka Keskerakonna ja EKRE saadikute algatatud põhiseaduse muudatus.", "In 2026 a constitutional amendment initiated by Centre Party and EKRE MPs was also rejected.")
ctx("car_tax", "Novembris 2026 lükati tagasi veel üks Isamaa eelnõu (25 poolt, 13 vastu).", "Another Isamaa bill was rejected in November 2026 (25 for rejecting, 13 against).")
ctx("food_vat", "Novembris 2026 lükati tagasi EKRE eelnõu langetada toidu käibemaks 9%-le.", "In November 2026 an EKRE bill to cut VAT on food to 9% was rejected.")
ctx("fuel_excise", "2026. aasta sügisel lükati tagasi ka EKRE, SDE ja Isamaa eelnõud kütuseaktsiisi langetamiseks.", "In autumn 2026 bills by EKRE, SDE and Isamaa to cut fuel excise were also rejected.")
ctx("child_benefit", "Oktoobris 2026 lükati tagasi veel üks Keskerakonna eelnõu sünnitoetuse ja lapsendamistoetuse tõstmiseks.", "Another Centre Party bill to raise the birth and adoption allowances was rejected in October 2026.")
ctx("renewables", "Detsembris 2026 võeti vastu seadus, mis lihtsustab tuule- ja päikeseparkide rajamist põlevkivi- ja turbakaevandusaladele.", "In December 2026 a law was passed making it easier to build wind and solar parks on oil shale and peat extraction sites.")

N = []
def new(id, topic, axis, pole, text, flip, info, yes, no, context, ballots):
    pair = lambda x: {"et": x[0], "en": x[1]}
    N.append({"id": id, "topic": topic, "axis": axis, "pole": pole, "et": text[0], "en": text[1], "info": pair(info),
              "means": {"yes": pair(yes), "no": pair(no)}, "context": pair(context), "variants": [{**pair(flip), "flip": True}],
              "ballots": [dict(zip(("mark", "type", "date", "agree", "note"), b)) for b in ballots]})

new("eu_relocation", "migration", "migration", 1,
    ("Seadusega tuleks välistada, et Eestisse paigutatakse ümber varjupaigataotlejaid teistest ELi riikidest.", "The law should rule out relocating asylum seekers from other EU countries to Estonia."),
    ("Seaduses ei ole vaja keelata varjupaigataotlejate ümberpaigutamist teistest ELi riikidest Eestisse.", "The law does not need to prohibit relocating asylum seekers from other EU countries to Estonia."),
    ("Kui mõni ELi riik on suure rändesurve all, aitavad teised: rahaga, ekspertidega või inimesi ümber paigutades. Iga riik otsustab ise, kuidas aitab. Eesti valitsus on otsustanud, et Eestisse inimesi ümber ei paigutata. Küsimus on selles, kas see põhimõte tuleks kirjutada ka seadusesse.",
     "When an EU country is under heavy migratory pressure, the others help with money, experts or by relocating people. Each country chooses how it helps. The Estonian government has decided that nobody will be relocated to Estonia. The question is whether this principle should also be written into law."),
    ("Seadus välistab ümberpaigutamise Eestisse; Eesti aitab teisi riike muul viisil.", "The law rules out relocation to Estonia; Estonia helps other countries in other ways."),
    ("Seaduses sellist keeldu pole; otsustab valitsus.", "The law has no such ban; the government decides."),
    ("Isamaa fraktsiooni eelnõu oleks sätestanud, et Eesti ei võta ümberasustamise ega ümberpaigutamise raames välismaalasi vastu, vaid täidab ELi solidaarsuskohustusi muul viisil. Eelnõu lükati novembris 2026 tagasi (38 poolt, 19 vastu).",
     "A bill by the Isamaa group would have laid down that Estonia does not take in foreigners through resettlement or relocation and meets its EU solidarity obligations in other ways. It was rejected in November 2026 (38 for rejecting, 19 against)."),
    [(1026, "REJ", "2026-11-19", "against", "Ümberpaigutamise välistamise eelnõu tagasilükkamine")])
new("border_control", "migration", "migration", 1,
    ("Eesti peaks kehtestama ajutise piirikontrolli Läti piiril ja Soome suunal.", "Estonia should introduce temporary border checks on the Latvian border and towards Finland."),
    ("Läti piiril ja Soome suunal ei ole ajutist piirikontrolli vaja.", "Temporary border checks on the Latvian border and towards Finland are not needed."),
    ("Küsimus on selles, kas Eesti peaks ebaseadusliku rände tõkestamiseks ajutiselt kontrollima ka piiriületusi Läti maismaapiiril ja Soome merepiiril.",
     "The question is whether, to stop illegal migration, Estonia should temporarily check crossings on its land border with Latvia and its sea border with Finland as well."),
    ("Läti ja Soome piiril kontrollitakse ajutiselt piiriületajaid.", "People crossing the Latvian and Finnish borders are checked for a time."),
    ("Läti ja Soome piiril ajutist kontrolli ei kehtestata.", "No temporary checks are introduced on the Latvian and Finnish borders."),
    ("EKRE fraktsiooni otsuse eelnõu oleks kohustanud valitsust viivitamatult kehtestama ajutise piirikontrolli Läti piiril ja Soome merepiiril. See sai detsembris 2026 14 poolt- ja 45 vastuhäält.",
     "A draft resolution by the EKRE group would have obliged the government to introduce temporary border control on the Latvian border and the Finnish sea border without delay. In December 2026 it got 14 votes for and 45 against."),
    [(1057, "FIN", "2026-12-16", "for", "Ettepanek kehtestada ajutine piirikontroll lõuna- ja põhjapiiril")])
new("euthanasia_vote", "values", None, 0,
    ("Rahvahääletusel tuleks küsida, kas eutanaasia peaks Eestis olema seaduslik.", "A referendum should be held on whether euthanasia should be legal in Estonia."),
    ("Eutanaasia seadustamise küsimust ei ole vaja rahvahääletusele panna.", "There is no need for a referendum on legalising euthanasia."),
    ("Küsimus on rahvahääletuse korraldamises, mitte eutanaasias endas. Rahvalt küsitaks, kas Eestis tuleks seadustada täisealise ja teovõimelise inimese õigus raske ja ravimatu haiguse korral meditsiinilise abiga elust lahkuda. Täpseid reegleid sellega ei kehtestataks.",
     "This is about holding a referendum, not about euthanasia itself. People would be asked whether Estonia should legalise the right of an adult with legal capacity who has a severe and incurable illness to end their life with medical help. It would not set any detailed rules."),
    ("Rahvas saab selles küsimuses hääletada.", "The people get to vote on this question."),
    ("Rahvahääletust sel teemal ei korraldata.", "No referendum is held on this subject."),
    ("Eesti 200 fraktsiooni otsuse eelnõu nägi ette panna küsimus rahvahääletusele 7. märtsil 2027. Ettepanek eelnõu tagasi lükata ei läinud detsembris 2026 läbi (12 poolt, 28 vastu).",
     "A draft resolution by the Eesti 200 group proposed putting the question to a referendum on 7 March 2027. A motion to reject it failed in December 2026 (12 for, 28 against)."),
    [(1076, "REJ", "2026-12-16", "against", "Eutanaasia rahvahääletuse eelnõu tagasilükkamine")])
new("restaurant_vat", "taxes", "econ", 1,
    ("Restoranides ja mujal toitlustuses peaks käibemaks olema madalam.", "VAT on restaurants and other catering should be lower."),
    ("Toitlustusele peaks kehtima tavaline käibemaksumäär.", "The standard VAT rate should apply to catering."),
    ("Praegu on restorani- ja toitlustusteenuse käibemaks 24%. Arutatud on selle langetamist 13%-le; alkohoolsetele jookidele see ei kehtiks. Madalam maks võiks teha väljas söömise odavamaks, kuid vähendaks riigi maksutulu.",
     "VAT on restaurant and catering services is now 24%. Cutting it to 13% has been discussed; this would not cover alcoholic drinks. A lower tax could make eating out cheaper but would reduce state revenue."),
    ("Toitlustusele kehtib tavalisest madalam käibemaks.", "Catering gets a lower VAT rate than usual."),
    ("Toitlustusele kehtib tavaline käibemaks, nagu praegu.", "Catering keeps the standard VAT rate, as now."),
    ("Keskerakonna fraktsiooni eelnõu langetada restorani- ja toitlustusteenuse käibemaks 24%-lt 13%-le lükati novembris 2026 tagasi (38 poolt, 22 vastu).",
     "A bill by the Centre Party group to cut VAT on restaurant and catering services from 24% to 13% was rejected in November 2026 (38 for rejecting, 22 against)."),
    [(1016, "REJ", "2026-11-19", "against", "Toitlustuse käibemaksu langetamise eelnõu tagasilükkamine")])
new("dog_chain", "values", None, 0,
    ("Koerte püsiv ketis pidamine peaks olema keelatud.", "Keeping dogs permanently on a chain should be banned."),
    ("Koera püsivalt ketis pidamine peaks olema lubatud.", "Keeping a dog permanently on a chain should be allowed."),
    ("2026. aastal vastu võetud seadus keelab koerte püsiva ketis pidamise alates 1. jaanuarist 2027. Kes on seni oma koera ketis pidanud ega saa teda turvaliselt vabaks lasta, võib nii jätkata kuni 2032. aastani.",
     "A law adopted in 2026 bans keeping dogs permanently on a chain from 1 January 2027. Owners who have kept their dog on a chain and cannot safely let it loose may continue until 2032."),
    ("Koera ei tohi püsivalt ketis pidada.", "A dog may not be kept on a chain permanently."),
    ("Omanik võib koera püsivalt ketis pidada.", "The owner may keep a dog on a chain permanently."),
    ("Valitsuse eelnõu võeti oktoobris 2026 vastu 55 poolt- ja 11 vastuhäälega. Sama seadus kehtestas ka rangemad nõuded loomade varjupaikadele ja keelas zoofiilia.",
     "The government bill was passed in October 2026 by 55 to 11. The same law also set stricter requirements for animal shelters and banned zoophilia."),
    [(899, "FIN", "2026-10-21", "for", "Loomakaitseseaduse muutmine (koerte ketis pidamise keeld, varjupaikade nõuded)")])
new("pet_chip", "values", None, 0,
    ("Koerte ja kasside kiibistamine ning registreerimine peaks olema kohustuslik.", "Microchipping and registering dogs and cats should be mandatory."),
    ("Koera või kassi kiibistamine ja registreerimine peaks olema omaniku enda otsustada.", "Whether to microchip and register a dog or cat should be up to the owner."),
    ("2026. aastal vastu võetud seadus muudab koerte, kasside ja valgetuhkrute kiibistamise ja ühtsesse registrisse kandmise kohustuslikuks. Nii leiab kadunud looma omaniku kiiremini; omanikule lisandub kiibistamise kulu ja 12-eurone riigilõiv.",
     "A law adopted in 2026 makes it mandatory to microchip dogs, cats and ferrets and enter them in a single register. This helps find a lost animal's owner faster; the owner pays for the chip and a 12-euro state fee."),
    ("Kõik koerad ja kassid peavad olema kiibistatud ja registris.", "All dogs and cats must be chipped and registered."),
    ("Omanik otsustab ise.", "The owner decides."),
    ("Valitsuse eelnõu võeti oktoobris 2026 vastu 60 poolt- ja 10 vastuhäälega. Samas seaduses muudeti ka teisi loomapidamise ja loomatauditõrje nõudeid.",
     "The government bill was passed in October 2026 by 60 to 10. The same law also changed other rules on keeping animals and controlling animal diseases."),
    [(918, "FIN", "2026-10-28", "for", "Lemmikloomade kohustuslik kiibistamine ja register")])
new("fertility_care", "health", None, 0,
    ("Kui viljatusravi algas enne 40. eluaastat, peaks see olema naisele tasuta ka pärast 40-aastaseks saamist.", "If fertility treatment started before the age of 40, it should stay free for the woman after she turns 40."),
    ("Tasuta viljatusravi peaks lõppema naise 40-aastaseks saamisel ka siis, kui ravi on pooleli.", "Free fertility treatment should end when the woman turns 40, even if treatment is under way."),
    ("Praegu tasub Tervisekassa viljatusravi eest kuni 40-aastastele naistele. Küsimus on selles, kas enne 40. eluaastat alustatud ravi eest peaks tasuma ka edasi.",
     "The Health Insurance Fund now pays for fertility treatment for women up to the age of 40. The question is whether it should keep paying for treatment that started before 40."),
    ("Tervisekassa tasub pooleliolevat ravi ka pärast 40. eluaastat.", "The Health Insurance Fund keeps paying for treatment already under way after 40."),
    ("Vanusepiir jääb samaks ka pooleliolevale ravile.", "The age limit stays, including for treatment under way."),
    ("Riigikogu liikmete Lea Danilson-Järgi, Aivar Koka, Helir-Valdor Seederi ja Priit Sibula eelnõu lükati novembris 2026 tagasi (38 poolt, 31 vastu).",
     "A bill by MPs Lea Danilson-Järg, Aivar Kokk, Helir-Valdor Seeder and Priit Sibul was rejected in November 2026 (38 for rejecting, 31 against)."),
    [(983, "REJ", "2026-11-16", "against", "Viljatusravi vanusepiiri leevendamise eelnõu tagasilükkamine")])
new("bike_helmet", "justice", None, 0,
    ("Jalgratta ja kergliikuriga sõites peaks kiiver olema kõigile kohustuslik.", "Helmets should be mandatory for everyone riding a bicycle or an e-scooter."),
    ("Jalgratta ja kergliikuriga sõites ei peaks kiiver olema kõigile kohustuslik.", "Helmets should not be mandatory for everyone riding a bicycle or an e-scooter."),
    ("Küsimus on selles, kas teel jalgratta, kergliikuri (nt elektritõukeratta) või pisimopeediga sõites peaks kinnirihmatud kiivrit kandma iga sõitja, olenemata vanusest.",
     "The question is whether everyone riding a bicycle, a light personal vehicle (e.g. an e-scooter) or a mini-moped on the road should have to wear a fastened helmet, whatever their age."),
    ("Kiivrit peab kandma iga sõitja.", "Every rider has to wear a helmet."),
    ("Kiivrikohustust ei laiendata kõigile.", "The helmet requirement is not extended to everyone."),
    ("Priit Sibula eelnõu lükati novembris 2026 tagasi (46 poolt, 12 vastu).", "A bill by MP Priit Sibul was rejected in November 2026 (46 for rejecting, 12 against)."),
    [(1025, "REJ", "2026-11-25", "against", "Kiivrikohustuse eelnõu tagasilükkamine")])
new("tax_bank_data", "justice", None, 0,
    ("Maksuamet peaks saama maksude kontrollimisel nõuda pankadelt pangasaladusega kaitstud teavet.", "When checking taxes, the tax authority should be able to demand information protected by banking secrecy from banks."),
    ("Maksuamet ei peaks saama maksude kontrollimisel nõuda pankadelt pangasaladusega kaitstud teavet.", "When checking taxes, the tax authority should not be able to demand information protected by banking secrecy from banks."),
    ("2026. aastal vastu võetud seadus sätestab sõnaselgelt, et Maksu- ja Tolliamet võib maksumenetluses nõuda teavet ka pankadelt, sealhulgas pangasaladust. Seadus täpsustab ka, milliseid kontoandmeid amet küsida võib.",
     "A law adopted in 2026 states explicitly that the Tax and Customs Board may demand information from banks in tax proceedings, including information covered by banking secrecy. It also specifies which account data the authority may ask for."),
    ("Maksuamet saab kontrollimisel pankadelt infot.", "The tax authority gets information from banks when checking taxes."),
    ("Pangasaladus peaks kehtima ka maksuameti suhtes.", "Banking secrecy should hold against the tax authority too."),
    ("Valitsuse eelnõu võeti oktoobris 2026 vastu 55 poolt- ja 20 vastuhäälega. See puudutas ka Rahapesu Andmebüroo õigust saada andmeid.",
     "The government bill was passed in October 2026 by 55 to 20. It also covered the Financial Intelligence Unit's right to obtain data."),
    [(924, "FIN", "2026-10-28", "for", "Maksuameti ja Rahapesu Andmebüroo õigus saada pankadelt andmeid")])
new("defence_inquiry", "security", None, 0,
    ("Riigikogu peaks moodustama uurimiskomisjoni, et uurida kaitsevaldkonna raha kasutamist.", "The Riigikogu should set up a committee of inquiry into how defence money is used."),
    ("Kaitsevaldkonna raha kasutamise uurimiseks ei ole Riigikogu uurimiskomisjoni vaja.", "No Riigikogu committee of inquiry is needed into how defence money is used."),
    ("Riigikogu uurimiskomisjon uuriks kaitsevaldkonna finantsjuhtimist, lepingulisi kohustusi ja riigivara haldamist. Komisjoni kuuluks igast fraktsioonist üks liige ja üks fraktsioonitute esindaja.",
     "A Riigikogu committee of inquiry would look into financial management, contracts and the handling of state assets in defence. It would have one member from each parliamentary group and one representing non-affiliated MPs."),
    ("Riigikogu moodustab uurimiskomisjoni.", "The Riigikogu sets up a committee of inquiry."),
    ("Uurimiskomisjoni ei moodustata.", "No committee of inquiry is set up."),
    ("SDE fraktsiooni ja mitme saadiku eelnõu lükati detsembris 2026 tagasi (35 poolt, 14 vastu).", "A draft resolution by the SDE group and several MPs was rejected in December 2026 (35 for rejecting, 14 against)."),
    [(1040, "REJ", "2026-12-09", "against", "Kaitsevaldkonna uurimiskomisjoni eelnõu tagasilükkamine")])

p.write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
(ROOT / "data" / "review" / "batch_2026-12.json").write_text(json.dumps(N, ensure_ascii=False, indent=1), encoding="utf-8")
