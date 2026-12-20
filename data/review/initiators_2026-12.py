"""Corrections after comparing who proposed each bill with the official record (data/raw/drafts).
Safe to run again. Run after factcheck_2026-12.py and neutral_wording_2026-12.py.
"""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "questions.json"
data = json.loads(p.read_text(encoding="utf-8"))
Q = {q["id"]: q for q in data["questions"]}


def rep(qid, lang, old, new):
    text = Q[qid]["context"][lang]
    if new in text:
        return
    assert text.count(old) == 1, (qid, lang, old)
    Q[qid]["context"][lang] = text.replace(old, new)


# 2018: Karilaid and Sults (KESK), Madison and Põlluaas (EKRE), Gräzin and Milling (REF), Sibul and Kruusimäe (ISA)
rep("language_fines", "et", "EKRE liikmete (2023–2024) ja Isamaa liikmete (2018, 2021) eelnõud",
    "Keskerakonna, EKRE, Isamaa ja Reformierakonna liikmete (2018), Isamaa liikmete (2021) ning EKRE (2023–2024) eelnõud")
rep("language_fines", "en", "Bills by EKRE MPs (2023–2024) and Isamaa MPs (2018, 2021)",
    "Bills by Centre Party, EKRE, Isamaa and Reform Party MPs (2018), Isamaa MPs (2021) and EKRE (2023–2024)")
rep("child_benefit", "et", "SDE eelnõud nägid",
    "2022. aastal esitasid Keskerakonna, EKRE, Isamaa ja SDE saadikud ühise eelnõu tõsta esimese ja teise lapse toetus 60 eurolt 100 eurole; ettepanek see tagasi lükata (32 poolt, 56 vastu) ei läinud läbi, kuid seadusena eelnõu vastu ei võetud. SDE hilisemad eelnõud nägid")
rep("child_benefit", "en", "SDE's bills would",
    "In 2022 Centre Party, EKRE, Isamaa and SDE MPs tabled a joint bill to raise the benefit for the first and second child from €60 to €100; a motion to reject it (32 for, 56 against) failed, but the bill was never adopted. SDE's later bills would")
rep("free_kindergarten", "et", "SDE eelnõu oleks kaotanud lasteaia kohatasu, mida praegu maksavad vanemad omavalitsusele. Eelnõu lükati tagasi.",
    "SDE eelnõud (2020, 2025) oleksid kaotanud lasteaia kohatasu, mida praegu maksavad vanemad omavalitsusele; need lükati tagasi. Vabaerakonna 2018. aasta eelnõu tasuta kodulähedase lasteaiakoha tagamiseks ei jõudnud lõpphääletuseni.")
rep("free_kindergarten", "en", "SDE's bill would have abolished the kindergarten fee parents pay to their municipality. It was rejected.",
    "SDE bills (2020, 2025) would have abolished the kindergarten fee parents pay to their municipality; they were rejected. A 2018 Free Party bill to guarantee a free kindergarten place close to home never reached a final vote.")
rep("direct_president", "et", "Riigikogu liikmed esitasid 2015.", "Keskerakonna saadikud esitasid 2015.")
rep("direct_president", "en", "MPs tabled a constitutional amendment for direct presidential elections in 2015; in 2021 Kalle Grünthal proposed",
    "Centre Party MPs tabled a constitutional amendment for direct presidential elections in 2015; in 2021 Kalle Grünthal (then in the EKRE faction) proposed")
rep("direct_president", "et", "tegi Kalle Grünthal ettepaneku", "tegi Kalle Grünthal (toona EKRE fraktsioonis) ettepaneku")
rep("local_lists", "et", "Riigikogu liikmete Ants Froschi", "EKRE fraktsiooni liikmete Ants Froschi")
rep("local_lists", "en", "A 2023 bill by MPs Ants", "A 2023 bill by EKRE faction MPs Ants")
rep("local_referendum", "et", "Riigikogu liikmete Jaak Valge", "EKRE fraktsiooni liikmete Jaak Valge")
rep("local_referendum", "en", "A 2023 bill by MPs Jaak", "A 2023 bill by EKRE faction MPs Jaak")
rep("citizenship_birth", "et", "Isamaa ja EKRE ettepanek see tagasi lükata ei läinud läbi",
    "ettepanek see tagasi lükata (selle poolt hääletasid Isamaa ja EKRE) ei läinud läbi")
rep("citizenship_birth", "en", "an Isamaa/EKRE motion to reject it failed", "a motion to reject it (backed by Isamaa and EKRE) failed")
rep("voting_rights", "et", "lükati tagasi ka Isamaa ja EKRE liikmete", "lükati tagasi ka peamiselt Isamaa ja EKRE liikmete esitatud")
rep("voting_rights", "en", "with the same aim by Isamaa and EKRE MPs", "with the same aim, tabled mainly by Isamaa and EKRE MPs,")
rep("voting_rights", "et", "Varem lükati tagasi Isamaa (2022, 2023) ja EKRE (2023) eelnõud kolmandate riikide kodanike hääleõiguse kaotamiseks.",
    "Varem lükati tagasi Isamaa ja EKRE 2023. aasta eelnõud kolmandate riikide kodanike hääleõiguse kaotamiseks; Isamaa 2022. aasta eelnõu ei jõudnud lõpphääletuseni.")
rep("voting_rights", "en", "Earlier bills by Isamaa (2022, 2023) and EKRE (2023) to remove third-country citizens' voting rights were rejected.",
    "Earlier bills by Isamaa and EKRE in 2023 to remove third-country citizens' voting rights were rejected; a 2022 Isamaa bill never reached a final vote.")
rep("abortion_funding", "et", "Varro Vooglaiu eelnõu", "EKRE fraktsiooni liikme Varro Vooglaiu eelnõu")
rep("abortion_funding", "en", "Varro Vooglaid's bill", "A bill by EKRE faction MP Varro Vooglaid")
rep("fertility_care", "et", "Riigikogu liikmete Lea", "Isamaa fraktsiooni liikmete Lea")
rep("fertility_care", "en", "A bill by MPs Lea", "A bill by Isamaa faction MPs Lea")
rep("bike_helmet", "et", "Priit Sibula", "Isamaa fraktsiooni liikme Priit Sibula")
rep("bike_helmet", "en", "by MP Priit Sibul", "by Isamaa faction MP Priit Sibul")
rep("double_mandate", "et", "Ka 2026. aastal lükati tagasi eelnõu", "2026. aastal lükati tagasi ka Keskerakonna fraktsiooni liikme Andrei Korobeiniku eelnõu")
rep("double_mandate", "en", "In 2026 a bill under which", "In 2026 a bill by Centre Party faction MP Andrei Korobeinik under which")
p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("ok", len(Q))
