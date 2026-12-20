"use strict";
// Everything runs in the browser. Answers are never sent anywhere;
// they are kept in localStorage only so a reload does not lose progress.

const T = {
  et: {
    beta: "testversioon",
    introPill: "Riigikogu valimised 2027",
    title: "Kelle hääletused vastavad sinu vaadetele?",
    lede: "Vasta väidetele. Me võrdleme su vastuseid sellega, kuidas erakonnad ja Riigikogu liikmed on päriselt hääletanud – mitte sellega, mida nad lubavad.",
    facts: [
      ["democracy", "Iga väide põhineb tegelikel Riigikogu hääletustel aastatest 2015–2026. Iga hääletuse juures näed ametlikku eelnõu kokkuvõtet."],
      ["chart", "Tulemus näitab, millise erakonna ja millise saadiku hääletused on sinu vaadetele kõige lähemal."],
      ["lock", "Kõik arvutused toimuvad sinu brauseris. Vastuseid ei saadeta kuhugi."],
    ],
    chooseLength: "Vali testi pikkus",
    modes: {
      quick: ["bolt", "Kiire", n => `${n} väidet · ~3 min`, "Üldine pilt"],
      standard: ["clock", "Tavaline", n => `${n} väidet · ~7 min`, "Soovitatud"],
      thorough: ["target", "Põhjalik", n => `kõik ${n} väidet · ~20 min`, "Kõige täpsem"],
    },
    resume: (a, n) => `Sul on pooleli test: ${a}/${n} vastatud.`,
    resumeBtn: "Jätka",
    resultsBtn: "Vaata tulemust",
    back: "← Tagasi",
    skip: "Jäta vahele →",
    moreInfo: "Mida see tähendab?",
    infoBg: "Taust",
    ifYes: "Kui oled nõus",
    ifNo: "Kui ei ole nõus",
    readMore: "Loe lähemalt Riigikogu kodulehelt",
    prioPill: () => "Viimane samm",
    prioQ: ["Mis on sinu jaoks nendel valimistel kõige tähtsam?", "Kas mõni teine valdkond on ka eriti tähtis?"],
    prioHint: [
      "Erakonnad on eri teemadel hääletanud erinevalt. Vali valdkond, mis on sulle kõige tähtsam – selle väited loevad sinu tulemuses <b>kaks korda</b> rohkem kui teised. Kui kõik on võrdselt tähtsad, vali viimane vastus.",
      "Teisena valitud valdkonna väited loevad <b>1,5 korda</b> rohkem. Kui teist sellist valdkonda pole, vali viimane vastus.",
    ],
    prioEqual: "Kõik on võrdselt tähtsad",
    prioNone: "Ei, muud mitte",
    prioCount: n => `Sinu vastuseid: ${n}`,
    topicsChosen: "Sinu prioriteedid",
    noTopics: "kõik võrdselt tähtsad",
    heroPill: "Sinu tulemus",
    heroKicker: "Sinu vastustele on kõige lähemal",
    close: (a, b) => `${a} ja ${b} on sinu vastustega peaaegu võrdselt lähedal – vahe on alla 4 protsendipunkti.`,
    answeredNote: (a, n) => `Vastasid ${a} väitele ${n}-st.`,
    more: n => `Vasta veel ${n} väitele`,
    moreHint: n => `Kokku on ${n} väidet – mida rohkem vastad, seda täpsem on tulemus.`,
    partiesTitle: "Kattuvus erakondadega",
    partyNoteTitle: "Kuidas seda arvutatakse?",
    partyNote: "Erakonna seisukoht = tema praeguste liikmete keskmine hääl. Erakonda vahetanud saadiku hääl läheb erakonnale, kuhu ta praegu kuulub. Klõpsa erakonnal, et näha võrdlust väidete kaupa.",
    mpsBasis: n => `Põhineb ${n} saadiku häältel.`,
    noVote: (list, d) => `Erakonnaregistri järgi (seisuga ${d}) ei ole järgmistel erakondadel ühtegi liiget, kes oleks 2015–2026 Riigikogus hääletanud, seega nende kohta tulemust arvutada ei saa: ${list}.`,
    othersTitle: n => `Teised registreeritud erakonnad (${n})`,
    othersSource: d => `Erakonnaregister, seisuga ${d}.`,
    noRecordReason: "Ükski praegune liige pole 2015–2026 Riigikogus hääletanud – tulemust ei saa arvutada.",
    fewMPsReason: n => `Riigikogus on hääletanud ainult ${n} praegust liiget – eraldi tulemuseks liiga vähe. Nende hääled on arvestatud erakonnale, kelle fraktsioonis nad hääletamise ajal olid.`,
    sameVoters: n => `Need kaks erakonda hääletasid 2015–2026 peaaegu alati samamoodi – vastupidi ainult ${n} väite puhul –, seega ei saa hääletuste põhjal neid sinu jaoks usaldusväärselt eristada.`,
    tbPill: "Lisaväide",
    tbHint: "Kaks erakonda on sinu tulemustes peaaegu võrdsed. Need lisaväited on teemadel, kus nad hääletasid erinevalt – nii saab neid eristada.",
    tbCounter: (i, max) => `Lisaväide ${i} (kuni ${max})`,
    tbNote: n => `Sealhulgas ${n} ${n === 1 ? "lisaväide" : "lisaväidet"}, et eristada kahte peaaegu võrdset erakonda.`,
    axesTitle: "Sinu vaated teemade kaupa",
    axesLede: "Iga kaart on üks poliitiline küsimus. Mida lähemal on erakond sinule, seda sarnasemalt on ta selles valdkonnas hääletanud.",
    axisBasis: n => `Põhineb ${n} sinu vastatud väitel`,
    axisNoData: list => `Nende väidete kohta andmed puuduvad: ${list}.`,
    notEnough: "Sellel teemal sa väidetele ei vastanud.",
    areasTitle: "Kattuvus valdkondade kaupa",
    areasLede: "Kui palju iga erakonna hääletused kattuvad sinu vastustega igas valdkonnas eraldi. Nii näed, kus sa erakonnaga nõustud ja kus mitte.",
    you: "Sina",
    mpTitle: "Sinuga kõige sarnasemalt hääletanud saadikud",
    notRunning: p => `Ei kandideeri 2027. aasta valimistel, seega ei ole pingereas. Erakonna hääletused kattuvad sinu vastustega ${p}%.`,
    runUnclear: "Valimistel osalemine pole veel kinnitatud.",
    candTitle: "Kandidaadid sinu ringkonnas",
    candPick: "Vali oma valimisringkond",
    candEmpty: "Vali ringkond, et näha, kes seal kandideerivad ja kui sarnaselt nad sinuga on hääletanud.",
    candStamp: d => `Siin on ainult juba avalikustatud kandidaadid (seisuga ${d}). Erakonnad on nimesid avaldanud eri tempos, seega ei näita nimede arv midagi erakonna kohta. Ametlikud nimekirjad registreeritakse hiljemalt 26. jaanuaril 2027.`,
    candHowTitle: "Kuidas kandidaate võrreldakse?",
    candHow: "Kui kandidaat on Riigikogus hääletanud, loeb tema enda hääl. Väidete puhul, mille hääletusel ta ei osalenud, kasutame selle erakonna seisukohta, kelle nimekirjas ta kandideerib. Nii võrreldakse kõiki samade väidete põhjal ja keegi ei jää välja ega tõuse esile lihtsalt sellepärast, et tema kohta on vähe andmeid. Kandidaat, kellel oma hääli pole, saab erakonna tulemuse.",
    candCount: n => (n === 1 ? "1 avalikustatud kandidaat" : `${n} avalikustatud kandidaati`),
    candNone: "Selle ringkonna avalikustatud kandidaate me veel ei leidnud.",
    candParty: p => `Oma hääli nende väidete kohta pole, seega kehtib erakonna tulemus (${p}%):`,
    candNoResult: "Erakonna ega kandidaatide kohta hääletusi pole, seega tulemust arvutada ei saa:",
    lead: "esinumber",
    ownVotes: (n, m) => `hääletas ise ${n} väite puhul ${m}-st`,
    formerly: list => `varem ${list}`,
    notRunningTop: (n, p) => `${n} hääletused kattuvad sinu vastustega veel rohkem või sama palju (${p}%), kuid see erakond 2027. aastal ei kandideeri.`,
    filled: "Oma hääl puudub – kasutatud on erakonna seisukohta.",
    partyPos: "erakond",
    runsIn: d => `kandideerib: ${d}`,
    candSource: "Allikas",
    mpLede: "Need inimesed on ise Riigikogus hääletanud. Puuduva hääle asemel on kasutatud nende erakonna seisukohta.",
    moneyTitle: "Kust erakonnad raha saavad?",
    moneyLede: (a, b) => `Erakondade tulud ${a} kuni ${b}. Raha ei mõjuta sinu tulemust.`,
    moneyCats: { state: "riigitoetus", donations: "annetused", loans: "laenud", other: "liikmemaksud ja muu" },
    moneyTop: "Suurimad annetajad",
    moneyDonors: n => `Annetajaid kokku: ${n}.`,
    moneyNoTop: "Ühegi annetaja annetused ei ulatunud kokku 5000 euroni.",
    moneySource: "Allikas: Erakondade Rahastamise Järelevalve Komisjon (erjk.ee). Riigitoetus sõltub eelmiste valimiste tulemusest; laen tuleb tagasi maksta. Näidatud on kuni viis annetajat, kelle annetused on kokku vähemalt 5000 eurot.",
    mln: "mln",
    activeOnly: "Ainult praegused liikmed",
    overlap: n => `${n} ühist väidet`,
    breakdown: "Väidete kaupa",
    breakdownNote: "Sinu vastus ja see, kuidas erakonnad samas küsimuses hääletasid.",
    restart: "Alusta uuesti",
    methodLink: "Metoodika",
    source: d => `Andmed: Riigikogu avaandmed (CC BY-SA 3.0), seisuga ${d}`,
    stamp: (n, b) => `Kokku ${n} väidet · ${b} hääletust`,
    howVoted: "Kuidas erakonnad hääletasid",
    answers: ["Täiesti nõus", "Pigem nõus", "Neutraalne / ei tea", "Pigem ei ole nõus", "Üldse ei ole nõus"],
    skipped: "Vahele jäetud",
    counter: (i, n) => `${i} / ${n}`,
    votesHeading: "Hääletused, millel väide põhineb",
    typeFIN: "lõpphääletus", typeREJ: "ettepanek eelnõu tagasi lükata",
    agreeDir: agree => agree === "for" ? "Väitega nõustuja hääletaks: poolt" : "Väitega nõustuja hääletaks: vastu",
    nva: "Opositsiooni ettepanek: kohal olnud, kuid mitte hääletanud saadik loetakse vastuhääleks.",
    byParty: "Erakonnad praeguse liikmesuse järgi:",
    officialSummary: "Ametlik kokkuvõte (Riigikogu)",
    noSummary: "Ametlikku kokkuvõtet pole; sisu on pealkirjas.",
    initiator: "Algataja",
    totals: t => `poolt ${t.for}, vastu ${t.against}${t.neutral ? `, erapooletu ${t.neutral}` : ""}`,
    status: "Menetluse seis",
    billLink: "Eelnõu Riigikogu lehel",
    agree: "poolt", disagree: "vastu", mixed: "lõhenenud", noSide: "ei poolt ega vastu", satOut: "enamik ei hääletanud", noData: "andmed puuduvad",
    ind: "fraktsioonitu", noParty: "erakonnatu",
    dec: { POOLT: "poolt", VASTU: "vastu", ERAPOOLETU: "erapooletu", EI_HAALETANUD: "ei hääletanud", PUUDUB: "puudus" },
    yourAnswer: "Sina", theirPos: "Hääletas",
    partyNow: "Erakond", since: d => `liige alates ${d}`, noPartyLong: "erakonnatu (erakonnaregistri järgi)",
    factionHistory: "Riigikogus", now: "praegu",
    statuses: {
      AVALDATUD_RIIGITEATAJAS: "vastu võetud ja avaldatud Riigi Teatajas",
      TAGASI_LYKATUD: "tagasi lükatud", TAGASI_VOETUD: "algataja võttis tagasi",
      I_LUGEMINE_LOPETATUD: "esimene lugemine lõpetatud, seadusena vastu võtmata",
      SAADETUD_III_LUGEMISELE: "menetluses (saadetud kolmandale lugemisele)",
      UUESTI_ARUTAMINE: "vastu võetud, kuid saadetud uuesti arutamisele",
      TEISTKORDNE_MENETLEMINE: "vastu võetud, kuid saadetud teistkordsele menetlemisele",
      II_LUGEMINE_KATKESTATUD: "teine lugemine katkestatud",
    },
  },
  en: {
    beta: "test version",
    introPill: "Estonian election 2027",
    title: "Whose votes match your views?",
    lede: "Answer the statements. We compare your answers with how parties and MPs actually voted in parliament – not with what they promise.",
    facts: [
      ["democracy", "Every statement is based on real Riigikogu votes from 2015–2026, with the official bill summary next to each vote."],
      ["chart", "The result shows which party and which MPs voted closest to your views."],
      ["lock", "Everything is computed in your browser. Your answers are not sent anywhere."],
    ],
    chooseLength: "Choose test length",
    modes: {
      quick: ["bolt", "Quick", n => `${n} statements · ~3 min`, "Rough picture"],
      standard: ["clock", "Standard", n => `${n} statements · ~7 min`, "Recommended"],
      thorough: ["target", "Thorough", n => `all ${n} statements · ~20 min`, "Most accurate"],
    },
    resume: (a, n) => `You have a test in progress: ${a}/${n} answered.`,
    resumeBtn: "Continue",
    resultsBtn: "See result",
    back: "← Back",
    skip: "Skip →",
    moreInfo: "What does this mean?",
    infoBg: "Background",
    ifYes: "If you agree",
    ifNo: "If you disagree",
    readMore: "Read more on the Riigikogu website",
    prioPill: () => "Last step",
    prioQ: ["What matters most to you in this election?", "Is another area especially important too?"],
    prioHint: [
      "Parties have voted differently on different topics. Pick the area that matters most to you – its statements count <b>twice</b> as much in your result. If everything matters equally, pick the last option.",
      "Statements in the area you pick second count <b>1.5 times</b>. If there is no such area, pick the last option.",
    ],
    prioEqual: "Everything matters equally",
    prioNone: "No, nothing else",
    prioCount: n => `Your answers: ${n}`,
    topicsChosen: "Your priorities",
    noTopics: "everything equally",
    heroPill: "Your result",
    heroKicker: "Closest to your answers",
    close: (a, b) => `${a} and ${b} are almost equally close to your answers – less than 4 points apart.`,
    answeredNote: (a, n) => `You answered ${a} of ${n} statements.`,
    more: n => `Answer ${n} more`,
    moreHint: n => `There are ${n} statements in total – the more you answer, the more accurate the result.`,
    partiesTitle: "Match with parties",
    partyNoteTitle: "How is this calculated?",
    partyNote: "A party's position = the average vote of its current members. An MP who switched party counts for the party they belong to now. Click a party to compare statement by statement.",
    mpsBasis: n => `Based on the votes of ${n} MPs.`,
    noVote: (list, d) => `According to the party register (as of ${d}), these parties have no members who voted in the Riigikogu in 2015–2026, so no result can be calculated for them: ${list}.`,
    othersTitle: n => `Other registered parties (${n})`,
    othersSource: d => `Party register, as of ${d}.`,
    noRecordReason: "None of its current members voted in the Riigikogu in 2015–2026 – no result can be calculated.",
    fewMPsReason: n => `Only ${n} current members have voted in the Riigikogu – too few for a result of its own. Their votes count for the faction they were in when they voted.`,
    sameVoters: n => `These two parties voted the same way almost every time in 2015–2026 – in opposite directions on only ${n} statements – so their votes cannot reliably tell them apart for you.`,
    tbPill: "Extra statement",
    tbHint: "Two parties are almost level in your results. These extra statements are on issues where they voted differently, to tell them apart.",
    tbCounter: (i, max) => `Extra statement ${i} (up to ${max})`,
    tbNote: n => `Including ${n} extra ${n === 1 ? "statement" : "statements"} to separate two parties that were almost level.`,
    axesTitle: "Your views by theme",
    axesLede: "Each card is one political question. The closer a party is to you, the more similarly it voted in that area.",
    axisBasis: n => `Based on ${n} statements you answered`,
    axisNoData: list => `No data on these statements for: ${list}.`,
    notEnough: "You did not answer any statements on this theme.",
    areasTitle: "Match by area",
    areasLede: "How closely each party's votes match your answers in each area separately – so you can see where you agree with a party and where you don't.",
    you: "You",
    mpTitle: "MPs who voted most like you",
    notRunning: p => `Not running in the 2027 election, so not ranked. Its votes match ${p}% of your answers.`,
    runUnclear: "Not yet confirmed whether it will run.",
    candTitle: "Candidates in your district",
    candPick: "Choose your electoral district",
    candEmpty: "Choose a district to see who is running there and how closely their votes match your views.",
    candStamp: d => `Only candidates already announced are listed (as of ${d}). Parties publish names at different speeds, so the number of names says nothing about a party. The official lists will be registered by 26 January 2027.`,
    candHowTitle: "How are candidates compared?",
    candHow: "If a candidate has voted in the Riigikogu, their own vote counts. For statements they did not vote on, we use the position of the party on whose list they are running. Everyone is compared on the same statements, so nobody is left out or stands out just because there is little data about them. A candidate with no votes of their own gets the party's result.",
    candCount: n => (n === 1 ? "1 candidate announced" : `${n} candidates announced`),
    candNone: "We have not found any announced candidates here yet.",
    candParty: p => `No votes of their own on these statements, so the party's result applies (${p}%):`,
    candNoResult: "Neither the party nor these candidates have votes on record, so no result can be calculated:",
    lead: "lead candidate",
    ownVotes: (n, m) => `own vote on ${n} of ${m} statements`,
    formerly: list => `formerly ${list}`,
    notRunningTop: (n, p) => `${n} matches your answers as much or more (${p}%), but it is not running in 2027.`,
    filled: "No vote of their own – the party's position is used.",
    partyPos: "party",
    runsIn: d => `running in ${d}`,
    candSource: "Source",
    mpLede: "These people have voted in the Riigikogu themselves. Where a vote is missing, their party's position is used.",
    moneyTitle: "Where do parties get their money?",
    moneyLede: (a, b) => `Party income from ${a} to ${b}. Money does not affect your result.`,
    moneyCats: { state: "state funding", donations: "donations", loans: "loans", other: "member fees and other" },
    moneyTop: "Largest donors",
    moneyDonors: n => `Donors in total: ${n}.`,
    moneyNoTop: "No donor gave €5,000 or more in total.",
    moneySource: "Source: Political Parties Financing Surveillance Committee (erjk.ee). State funding depends on the previous election result; loans must be repaid. Up to five donors who gave at least €5,000 in total are shown.",
    mln: "m",
    activeOnly: "Current members only",
    overlap: n => `${n} shared statements`,
    breakdown: "Statement by statement",
    breakdownNote: "Your answer and how the parties voted on the same question.",
    restart: "Start over",
    methodLink: "Methodology",
    source: d => `Data: Riigikogu open data (CC BY-SA 3.0), as of ${d}`,
    stamp: (n, b) => `${n} statements · ${b} votes in total`,
    howVoted: "How the parties voted",
    answers: ["Strongly agree", "Agree", "Neutral / don't know", "Disagree", "Strongly disagree"],
    skipped: "Skipped",
    counter: (i, n) => `${i} / ${n}`,
    votesHeading: "Votes this statement is based on",
    typeFIN: "final vote", typeREJ: "motion to reject the bill",
    agreeDir: agree => agree === "for" ? "Someone who agrees would vote: for" : "Someone who agrees would vote: against",
    nva: "Opposition motion: MPs present but not voting count as voting against.",
    byParty: "Parties by current membership:",
    officialSummary: "Official summary (Riigikogu, in Estonian)",
    noSummary: "No official summary; the title states the content.",
    initiator: "Initiated by",
    totals: t => `for ${t.for}, against ${t.against}${t.neutral ? `, abstain ${t.neutral}` : ""}`,
    status: "Status",
    billLink: "Bill on riigikogu.ee",
    agree: "for", disagree: "against", mixed: "split", noSide: "neither for nor against", satOut: "mostly did not vote", noData: "no data",
    ind: "non-affiliated", noParty: "no party",
    dec: { POOLT: "for", VASTU: "against", ERAPOOLETU: "abstain", EI_HAALETANUD: "did not vote", PUUDUB: "absent" },
    yourAnswer: "You", theirPos: "Voted",
    partyNow: "Party", since: d => `member since ${d}`, noPartyLong: "no party (per the party register)",
    factionHistory: "In parliament", now: "now",
    statuses: {
      AVALDATUD_RIIGITEATAJAS: "passed and published",
      TAGASI_LYKATUD: "rejected", TAGASI_VOETUD: "withdrawn by initiator",
      I_LUGEMINE_LOPETATUD: "first reading completed, never adopted",
      SAADETUD_III_LUGEMISELE: "in progress (sent to third reading)",
      UUESTI_ARUTAMINE: "passed, but sent back for reconsideration",
      TEISTKORDNE_MENETLEMINE: "passed, but returned for a second debate",
      II_LUGEMINE_KATKESTATUD: "second reading suspended",
    },
  },
};

// Priority areas for the last step. Each groups related topics so the choice stays short.
const AREAS = [
  { id: "security", icon: "security", topics: ["security", "foreign"], et: "Julgeolek ja välispoliitika", en: "Security and foreign policy" },
  { id: "economy", icon: "taxes", topics: ["taxes", "work"], et: "Maksud, töö ja majandus", en: "Taxes, work and the economy" },
  { id: "welfare", icon: "family", topics: ["family", "social", "health"], et: "Pered, sotsiaalne kindlus ja tervis", en: "Families, social security and health" },
  { id: "culture", icon: "education", topics: ["education", "language", "media"], et: "Haridus, keel ja meedia", en: "Education, language and media" },
  { id: "migration", icon: "migration", topics: ["migration"], et: "Ränne ja kodakondsus", en: "Migration and citizenship" },
  { id: "values", icon: "values", topics: ["values", "justice", "democracy"], et: "Väärtused, õigus ja demokraatia", en: "Values, law and democracy" },
  { id: "energy", icon: "energy", topics: ["energy"], et: "Kliima ja energia", en: "Climate and energy" },
];
const PRIO_WEIGHTS = [2, 1.5];
// icon and colour per result axis, matching the topic colours used in the quiz
const AXIS_STYLE = { econ: "taxes", values: "values", security: "security", migration: "migration", climate: "energy" };

// Small line icons (24×24, stroke).
const ICONS = {
  taxes: '<path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
  work: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
  social: '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
  family: '<circle cx="9" cy="7" r="3"/><circle cx="17" cy="9" r="2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M16 14c2.8 0 5 1.8 5 5"/>',
  health: '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
  education: '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
  language: '<path d="M4 5h16v10H9l-5 4z"/>',
  media: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="m8 3 4 4 4-4"/>',
  values: '<path d="m12 3 2.7 5.6 6.1.8-4.5 4.2 1.1 6L12 16.8 6.6 19.6l1.1-6-4.5-4.2 6.1-.8z"/>',
  justice: '<path d="M12 3v18M7 21h10M4 7h16M4 7l-2.5 6a2.5 2.5 0 0 0 5 0zM20 7l-2.5 6a2.5 2.5 0 0 0 5 0z"/>',
  democracy: '<rect x="4" y="11" width="16" height="10" rx="1"/><path d="M8 11V4h8v7M10 7h4"/>',
  security: '<path d="M12 3 20 6v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
  foreign: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9s-1.3 6.5-3.8 9c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
  migration: '<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
  energy: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  star: '<path d="m12 3 2.7 5.6 6.1.8-4.5 4.2 1.1 6L12 16.8 6.6 19.6l1.1-6-4.5-4.2 6.1-.8z"/>',
  chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
  grid: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
  list: '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
  lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
  bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
  check: '<path d="m5 12 5 5L20 7"/>',
  scale: '<path d="M12 3v18M7 21h10M3 7h18"/><path d="m6 7-3 8a3 3 0 0 0 6 0Z"/><path d="m18 7-3 8a3 3 0 0 0 6 0Z"/>',
  cross: '<path d="M6 6l12 12M18 6 6 18"/>',
  link: '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
  book: '<path d="M4 5a2 2 0 0 1 2-2h14v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
  person: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>',
};
// Hue per topic, used for the pill and the card's top edge.
const HUES = { taxes: 42, work: 24, social: 350, family: 330, health: 5, education: 275, language: 295, media: 315,
  values: 255, justice: 230, democracy: 190, security: 210, foreign: 170, migration: 150, energy: 125, star: 45 };
const icon = (k, size = 16) => `<svg viewBox="0 0 24 24" width="${size}" height="${size}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[k] || ""}</svg>`;
const pill = (k, label) => `${icon(k)}<span>${label}</span>`;

const ANSWER_VALUES = [1, 0.5, 0, -0.5, -1];
const LETTERS = "ABCDEFGHIJ";
const PARTY_ORDER = ["REF", "E200", "SDE", "ISA", "KESK", "EKRE", "ERK"];
const MODE_SIZES = { quick: 15, standard: 30, thorough: Infinity };
// "MPs who voted most like you" lists only people with their own votes on at least this share of the
// answered statements. Missing votes are filled in from their party, so the bar can be low: with a
// quarter of the votes known the score is off by 4–5 points, against 12 when scored on own votes only.
const MIN_MP_OVERLAP = 0.25;
const SAT_OUT = 1 / 3;       // below this share of present members taking a position, show "mostly did not vote"
// A party with fewer members who ever voted in the Riigikogu than this gets no result of its own:
// a handful of individual votes is too thin to compare. Its members count for the faction they
// were in when they voted.
const FEW_MPS = 8;
// Voting against a motion to reject only lets a bill continue; it says less than a final vote.
const REJ_WEIGHT = 0.5;
// Older parliaments count less: parties and their people change over time.
const TERM_WEIGHT = { 15: 1, 14: 0.75, 13: 0.5 };
const CLOSE = 0.04;          // results closer than this are called a near tie
const TIEBREAK_MAX = 5;      // at most this many extra statements to separate a near tie
// Tie-breakers only for parties that voted in opposite directions on at least this many statements.
// Reform and E200 did so on only 4 (2015–2026): tie-breakers between them only picked up differences
// between eras (Reform's opposition years, or one E200 MP's votes from another party), and moved
// real Reform MPs to E200 in the check. For such pairs the result says they cannot be told apart.
const TIEBREAK_MIN_PAIR = 10;
const SEGMENTS_MAX = 40;     // up to this many statements the progress bar shows one segment per statement
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

let D, lang = "et", busy = false;
// answers: what the person answered to the wording they saw; variant: which wording (0 = main) they saw.
const freshState = () => ({ v: STATE_VERSION, mode: null, qset: [], idx: 0, answers: {}, variant: {}, prio: [], prioStep: 0, tb: [] });
const STATE_VERSION = 2;
const REWORDED = ("bank_tax fuel_excise cut_spending hate_speech surrogacy_ban church_law revoke_citizenship ukraine_support reservist_guns citizenship_language citizenship_birth taxi_language language_fines nuclear climate_law voting_age_16 estonian_schools alcohol_excise dual_citizenship cohabitation drunk_driving citizens_initiative landmines defence_spending rideshare equal_treatment taxfree_minwage sick_pay party_finance pension_increase").split(" ");
let S = freshState();

const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const t = k => T[lang][k];
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const mean = a => a.reduce((s, x) => s + x, 0) / a.length;
const pct = x => Math.round(x * 100);
const store = {
  get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } },
};
const persist = () => store.set("hk-state", S);
const Qby = id => D.questions.find(q => q.id === id);
const answeredIds = () => S.qset.filter(id => S.answers[id] != null);

// ---------- wording ----------

const wording = q => (S.variant[q.id] ? q.variants[S.variant[q.id] - 1] : q);
const text = q => wording(q)[lang];
// +1 if the shown wording points the same way as the main statement, -1 if it is the opposite wording
const sign = id => (wording(Qby(id)).flip ? -1 : 1);
// the answer turned into the main statement's direction; all scoring uses this
const ans = id => (S.answers[id] == null ? S.answers[id] : S.answers[id] * sign(id));
const pickVariant = q => Math.floor(Math.random() * (1 + (q.variants?.length || 0)));

// ---------- positions ----------

// One vote, turned into the statement's direction: +1 agrees, -1 disagrees, 0 no position, null no data.
function ballotPosition(code, b) {
  let v;
  if (code === "POOLT") v = 1;
  else if (code === "VASTU") v = -1;
  else if (code === "ERAPOOLETU") v = 0;
  else if (code === "EI_HAALETANUD") v = b.nonvoteAgainst ? -1 : 0;
  else return null;
  return b.agree === "for" ? v : -v;
}
const tookPosition = (code, b) => code === "POOLT" || code === "VASTU" || code === "ERAPOOLETU" || (code === "EI_HAALETANUD" && b.nonvoteAgainst);

const ballotWeight = (b, ballot) => (b.type === "REJ" ? REJ_WEIGHT : 1) * (TERM_WEIGHT[ballot.term] ?? 1);
// weighted mean of [value, weight] pairs
const wmean = pairs => pairs.reduce((s, [v, w]) => s + v * w, 0) / pairs.reduce((s, [, w]) => s + w, 0);

// A vote counts for the party the MP belongs to today (party register). MPs who are in no party today,
// or in a party too small to score (FEW_MPS), count for the faction they were in when they voted.
function computePositions() {
  const size = {};
  for (const m of D.members) if (m.party) size[m.party] = (size[m.party] || 0) + 1;
  D.partySize = size;
  D.smallParties = Object.keys(size).filter(p => D.parties[p] && size[p] < FEW_MPS);
  const current = Object.fromEntries(D.members.filter(m => D.parties[m.party] && size[m.party] >= FEW_MPS).map(m => [m.uuid, m.party]));
  const partyOf = (uuid, fac) => current[uuid] || (fac && D.parties[fac] && !D.smallParties.includes(fac) ? fac : null);
  D.partyPos = {}; D.partyShare = {}; D.mpPos = {}; D.ballotParty = {}; D.partyMPs = {};
  for (const q of D.questions) {
    const pAcc = {}, sAcc = {}, mAcc = {};
    for (const b of q.ballots) {
      const ballot = D.ballots[b.uuid];
      const w = ballotWeight(b, ballot);
      const per = {}, took = {};
      for (const [uuid, [code, fac]] of Object.entries(ballot.votes)) {
        const p = ballotPosition(code, b);
        if (p === null) continue;
        (mAcc[uuid] ||= []).push([p, w]);
        const party = partyOf(uuid, fac);
        if (party) {
          (per[party] ||= []).push(p);
          (took[party] ||= []).push(tookPosition(code, b) ? 1 : 0);
          (D.partyMPs[party] ||= new Set()).add(uuid);
        }
      }
      D.ballotParty[q.id + "|" + b.uuid] = Object.fromEntries(Object.keys(per).map(f => [f, { pos: mean(per[f]), share: mean(took[f]) }]));
      for (const f of Object.keys(per)) {
        (pAcc[f] ||= []).push([mean(per[f]), w]);
        (sAcc[f] ||= []).push([mean(took[f]), w]);
      }
    }
    D.partyPos[q.id] = Object.fromEntries(Object.entries(pAcc).map(([f, a]) => [f, wmean(a)]));
    D.partyShare[q.id] = Object.fromEntries(Object.entries(sAcc).map(([f, a]) => [f, wmean(a)]));
    D.mpPos[q.id] = Object.fromEntries(Object.entries(mAcc).map(([u, a]) => [u, wmean(a)]));
  }
  // how far apart each pair of parties is on a statement (0, 1 or 2); used to pick informative statements
  const codes = parties();
  for (const q of D.questions) {
    const dir = codes.map(f => direction(D.partyPos[q.id][f] ?? 0));
    q.gaps = [];
    for (let i = 0; i < dir.length; i++) for (let j = i + 1; j < dir.length; j++) q.gaps.push(Math.abs(dir[i] - dir[j]));
  }
}
// parties that get a result: those with enough voting MPs that run in 2027
const runs = c => D.running[c] !== "no";
const scored = c => D.parties[c] && D.partyMPs[c];
const parties = () => PARTY_ORDER.filter(c => scored(c) && runs(c));
const partyMatch = (code, ids = S.qset) => match(id => D.partyPos[id][code], ids, { noRecord: true });

const areaOf = topic => AREAS.find(a => a.topics.includes(topic))?.id;
function weightOf(id) {
  const i = S.prio.indexOf(areaOf(Qby(id).topic));
  return i === -1 ? 1 : PRIO_WEIGHTS[i];
}

// A position counts only by its direction: for (+1), against (−1) or split (0), with the same
// cut-off as the labels on the results page. Counting how uniformly a party voted favoured
// uniform parties: real SDE MPs answering with their own votes got E200 first (see methodology).
const SPLIT = 0.33;
const direction = p => (p > SPLIT ? 1 : p < -SPLIT ? -1 : 0);

// Agreement: does the party vote your way, weighted by how strongly you feel?
// sum(a·dir(p)) / sum(|a|), mapped from [-1, 1] to [0, 1]. "Neutral" answers carry no weight.
// noRecord: a statement where none of the party's current members voted counts as "no position"
// (50%) instead of being left out, so a new party is not judged on fewer, friendlier statements.
// For people, missing votes are filled in from their party first (personPos).
function match(posOf, ids = S.qset, { noRecord = false } = {}) {
  let num = 0, den = 0, n = 0;
  for (const id of ids) {
    const a = ans(id), p = posOf(id);
    if (a == null || a === 0 || (p == null && !noRecord)) continue;
    const w = weightOf(id);
    den += w * Math.abs(a);
    if (p == null) continue;
    num += w * a * direction(p);
    n++;
  }
  return { score: n ? (num / den + 1) / 2 : null, n };
}

function posLabel(p, share) {
  if (p == null) return [t("noData"), "pos-none"];
  if (share != null && share < SAT_OUT) return [t("satOut"), "pos-none"];
  if (p > SPLIT) return [t("agree"), "pos-agree"];
  if (p < -SPLIT) return [t("disagree"), "pos-disagree"];
  return [t("mixed"), "pos-mixed"];
}
// position relative to the wording the person saw
const shown = (id, p) => (p == null ? p : p * sign(id));

// ---------- question selection ----------

// Topics take turns in proportion to their size (from a random starting point), so short tests cover many
// fields without repeating the few statements of a small topic; topics with under SMALL_TOPIC statements
// count as one. Within a topic, prefer statements that separate the party pairs the test tells apart least
// so far (weighted random, so repeat takes get a different mix), but no statement gets more than
// WEIGHT_CAP times the average weight. pick() in scripts/check_balance.py mirrors this.
const SMALL_TOPIC = 5, WEIGHT_CAP = 1.5;
function pickQuestions(n, exclude = new Set()) {
  const size = {}, byTopic = {};
  for (const q of D.questions) size[q.topic] = (size[q.topic] || 0) + 1;
  for (const q of D.questions) if (!exclude.has(q.id)) (byTopic[size[q.topic] < SMALL_TOPIC ? "small" : q.topic] ||= []).push(q);
  const apart = D.questions[0].gaps.map(() => 0);
  const count = q => q.gaps.forEach((g, i) => { apart[i] += g; });
  for (const id of exclude) count(Qby(id));
  const topics = Object.values(byTopic).map(pool => ({ pool, size: pool.length, taken: Math.random() }));
  const picked = [];
  while (picked.length < n && topics.some(tp => tp.pool.length)) {
    const tp = topics.filter(x => x.pool.length).reduce((a, b) => (b.taken / b.size < a.taken / a.size ? b : a));
    const least = Math.min(...apart);
    const raw = tp.pool.map(q => (0.1 + q.gaps.reduce((s, g, i) => s + g / (1 + apart[i] - least), 0)) ** 2);
    const cap = WEIGHT_CAP * mean(raw), weights = raw.map(w => Math.min(w, cap));
    let r = Math.random() * weights.reduce((a, b) => a + b, 0), i = 0;
    while (i < weights.length - 1 && (r -= weights[i]) > 0) i++;
    const [q] = tp.pool.splice(i, 1);
    tp.taken++; picked.push(q.id); count(q);
  }
  for (const id of picked) S.variant[id] = pickVariant(Qby(id));
  return picked;
}

// ---------- screens ----------

function show(id) {
  for (const s of $$(".screen")) s.hidden = s.id !== id;
  window.scrollTo(0, 0);
  setTimeout(() => focusHeading($("#" + id)));  // after the screen has been filled in
}
// Answering rebuilds the buttons, which would drop keyboard focus to the top of the page and leave screen
// readers silent; move it to the new heading instead.
function focusHeading(box) {
  const h = box.querySelector("h1, h2");
  if (!h || document.activeElement?.closest(".lang, dialog")) return;
  h.tabIndex = -1;
  h.focus({ preventScroll: true });
}

function render() {
  if (!$("#intro").hidden) renderIntro();
  if (!$("#quiz").hidden) renderQuestion();
  if (!$("#results").hidden) renderResults();
  if (!$("#weights").hidden) renderWeights();
  if (!$("#method").hidden) renderMethod();
}

function applyLang() {
  document.documentElement.lang = lang;
  for (const el of $$("[data-t]")) {
    const v = t(el.dataset.t);
    if (typeof v === "string") el.textContent = v;
  }
  for (const b of $$("[data-lang]")) b.setAttribute("aria-pressed", b.dataset.lang === lang);
  $("#source").textContent = t("source")(D.generated);
  $("#stamp").textContent = t("stamp")(D.questions.length, Object.keys(D.ballots).length);
  $("#modalClose").setAttribute("aria-label", lang === "en" ? "Close" : "Sulge");
  $("#district").setAttribute("aria-label", lang === "en" ? "Electoral district" : "Valimisringkond");
  render();
}

function renderIntro() {
  $("#introPill").innerHTML = pill("democracy", t("introPill"));
  $("#facts").innerHTML = t("facts").map(([k, s]) => `<li><span class="ficon">${icon(k, 18)}</span><span>${s}</span></li>`).join("");
  $("#modes").innerHTML = Object.entries(t("modes")).map(([m, [ic, name, len, tag]]) => {
    const n = Math.min(MODE_SIZES[m], D.questions.length);
    return `<button class="card edge mode${m === "standard" ? " rec" : ""}" data-mode="${m}" style="--h:${m === "quick" ? 42 : m === "standard" ? 210 : 150}">
      <span class="mode-icon">${icon(ic, 20)}</span><b>${name}</b><span class="len">${len(n)}</span><span class="tag">${tag}</span></button>`;
  }).join("");
  const done = S.qset.filter(id => id in S.answers).length;
  $("#resume").innerHTML = S.qset.length
    ? `<div class="card resume"><span>${t("resume")(done, S.qset.length)}</span><button class="primary" id="resumeBtn">${done >= S.qset.length ? t("resultsBtn") : t("resumeBtn")}</button></div>`
    : "";
}

function startMode(mode) {
  S = { ...freshState(), mode };
  S.qset = pickQuestions(Math.min(MODE_SIZES[mode], D.questions.length));
  persist();
  show("quiz");
  renderQuestion();
}

// Progress: one segment per statement (answered / skipped / current) when the test is short enough,
// otherwise a single bar.
function segmentsHtml(n, idx, stateOf) {
  if (n > SEGMENTS_MAX) return `<div class="seg-bar"><i style="width:${(idx / n) * 100}%"></i></div>`;
  return Array.from({ length: n }, (_, i) => `<i class="${i === idx ? "cur" : stateOf(i)}"></i>`).join("");
}

function setHue(el, key) { el.style.setProperty("--h", HUES[key] ?? 210); }

function renderQuestion() {
  const q = Qby(S.qset[S.idx]);
  const n = S.qset.length;
  $("#segs").innerHTML = segmentsHtml(n, S.idx, i => {
    const a = S.answers[S.qset[i]];
    return a === undefined ? "" : a === null ? "skip" : "done";
  });
  setHue($("#qcard"), q.topic);
  const tb = S.tb.indexOf(q.id);
  $("#topicPill").innerHTML = pill(q.topic, esc(D.topics[q.topic][lang]));
  $("#qnum").textContent = String(S.idx + 1).padStart(2, "0");
  $("#counter").textContent = tb >= 0 ? t("tbCounter")(tb + 1, TIEBREAK_MAX) : t("counter")(S.idx + 1, n);
  $("#tbHint").hidden = tb < 0;
  $("#tbHint").innerHTML = tb < 0 ? "" : `<b>${icon("scale", 14)}${t("tbPill")}</b> ${t("tbHint")}`;
  $("#statement").textContent = text(q);
  $("#infobtn").innerHTML = `<span class="i" aria-hidden="true">i</span>${t("moreInfo")}`;
  fitStatementBox();
  const cur = S.answers[q.id];
  $("#answers").innerHTML = t("answers").map((label, i) => {
    const sel = cur === ANSWER_VALUES[i];
    return `<button class="opt${sel ? " sel" : ""}" data-answer="${i}" aria-pressed="${sel}">
      <span class="letter">${LETTERS[i]}</span><span class="otext">${label}</span><span class="radio"></span></button>`;
  }).join("");
  $("#back").textContent = t("back");
  $("#skip").textContent = t("skip");
  $("#back").disabled = S.idx === 0;
  enter($("#qcard"));
}

function enter(card) {
  card.classList.remove("out", "enter");
  focusHeading(card);
  if (reduceMotion) return;
  void card.offsetWidth;  // restart the animation
  card.classList.add("enter");
}

// Reserve the height of the longest statement in this test, so the answer buttons stay put
// when consecutive statements have a different number of lines.
function fitStatementBox() {
  const box = $("#statementBox"), h2 = $("#statement");
  const current = h2.textContent;
  box.style.minHeight = "";
  let max = 0;
  for (const id of S.qset) {
    h2.textContent = text(Qby(id));
    max = Math.max(max, box.offsetHeight);
  }
  h2.textContent = current;
  box.style.minHeight = `${max}px`;
}

function openSheet(hue, head, body, edge) {
  const sheet = $("#sheet");
  sheet.style.setProperty("--h", hue);
  sheet.style.setProperty("--edge", edge || "");
  $("#modalTitle").innerHTML = head;
  $("#modalBody").innerHTML = body;
  $("#modal").showModal();
  $("#modalBody").scrollTop = 0;
}

// Short name for a bill from our ballot note ("Koolilõuna toetuse tõstmise eelnõu tagasilükkamine (2016)"
// -> "Koolilõuna toetuse tõstmise eelnõu"). Brackets are dropped because some notes name the proposing
// party, and the quiz-time explanation must not. The official title is shown under it.
const billLabel = x => (x.note || x.title).replace(/\s*\([^)]*\)$/, "").replace(/ tagasilükkamine$/, "");

// The quiz-time explanation: background, what agreeing and disagreeing mean, and the bills to read.
// It never names parties or who proposed what, so it does not steer the answer.
function openInfo(q) {
  const flip = sign(q.id) < 0;
  const yes = q.means?.[flip ? "no" : "yes"]?.[lang], no = q.means?.[flip ? "yes" : "no"]?.[lang];
  const bills = [];
  for (const b of [...q.ballots].sort((a, c) => (a.date < c.date ? 1 : -1))) {
    const x = D.ballots[b.uuid];
    if (x.draftUrl && !bills.some(y => y.draftUrl === x.draftUrl)) bills.push(x);
  }
  const body = `
    <h2 class="sheet-title">${esc(text(q))}</h2>
    <div class="sheet-sec"><h4>${icon("book", 14)}${t("infoBg")}</h4><p>${esc(q.info[lang])}</p></div>
    ${yes ? `<div class="means">
      <div class="m yes"><b>${icon("check", 15)}${t("ifYes")}</b><p>${esc(yes)}</p></div>
      <div class="m no"><b>${icon("cross", 15)}${t("ifNo")}</b><p>${esc(no)}</p></div>
    </div>` : ""}
    ${bills.length ? `<div class="sheet-sec"><h4>${icon("link", 14)}${t("readMore")}</h4><ul class="links">${bills.slice(0, 3).map(x =>
      `<li><a href="${x.draftUrl}" target="_blank" rel="noopener">${esc(billLabel(x))}</a><small>${x.date.slice(0, 4)} · ${esc(x.title)}</small></li>`).join("")}</ul></div>` : ""}`;
  openSheet(HUES[q.topic] ?? 210, `<span class="pill">${pill(q.topic, esc(D.topics[q.topic][lang]))}</span>`, body);
}

// Background, who proposed what, and how each party voted on each ballot. Only shown with the results,
// so that party labels do not influence the answers.
function votesHtml(q) {
  const s = sign(q.id);
  const ballots = q.ballots.map(b => {
    const x = D.ballots[b.uuid];
    const agree = s < 0 ? (b.agree === "for" ? "against" : "for") : b.agree;
    const chips = parties().map(f => {
      const r = D.ballotParty[q.id + "|" + b.uuid][f];
      if (!r) return "";
      const [lbl, cls] = posLabel(r.pos * s, r.share);
      return `<span class="pp"><b>${D.parties[f].short}</b><span class="${cls}">${lbl}</span></span>`;
    }).join("");
    const status = t("statuses")[x.status] || x.status || "";
    return `<div class="ballot">
      <div class="bt">${esc(x.title)}</div>
      <div class="meta">${x.date} · ${t("type" + x.type)} · ${t("totals")(x.totals)}${x.initiators.length ? ` · ${t("initiator")}: ${esc(x.initiators.slice(0, 3).join(", "))}${x.initiators.length > 3 ? "…" : ""}` : ""}</div>
      <div class="dir">${t("agreeDir")(agree)}${b.nonvoteAgainst ? ` <span class="fine">${t("nva")}</span>` : ""}</div>
      <div class="fine" style="margin-top:6px">${t("byParty")}</div>
      <div class="row" style="margin:4px 0 6px">${chips}</div>
      <details><summary>${t("officialSummary")}</summary><blockquote>${x.intro ? esc(x.intro) : t("noSummary")}</blockquote></details>
      <div class="meta">${t("status")}: ${esc(status)} · <a href="${x.draftUrl}" target="_blank" rel="noopener">${t("billLink")}</a></div>
    </div>`;
  }).join("");
  return `<p>${esc(q.context[lang])}</p><h4>${t("votesHeading")}</h4>${ballots}`;
}

// Mark the choice, let the radio fill, slide the card out, then show the next statement.
function answer(v) {
  if (busy) return;
  S.answers[S.qset[S.idx]] = v;
  persist();
  const i = ANSWER_VALUES.indexOf(v);
  for (const b of $$("#answers .opt")) {
    const on = +b.dataset.answer === i;
    b.classList.toggle("sel", on);
    b.setAttribute("aria-pressed", on);
  }
  advance(next);
}
function advance(fn, card = $("#qcard")) {
  if (reduceMotion) return fn();
  busy = true;
  setTimeout(() => {
    card.classList.add("out");
    setTimeout(() => { busy = false; fn(); }, 170);
  }, 230);
}
function next() {
  if (S.idx < S.qset.length - 1) { S.idx++; persist(); renderQuestion(); }
  else if (S.tb.includes(S.qset[S.idx])) { if (!startTieBreak()) { show("results"); renderResults(); } }
  else { S.prioStep = 0; persist(); show("weights"); renderWeights(); }
}
function back() {
  if (busy || S.idx === 0) return;
  S.idx--; persist(); renderQuestion();
}

// ---------- last step: what matters most ----------

// Two short multiple-choice questions instead of starring topics: first and second priority.
function areaCounts() {
  const counts = {};
  for (const id of answeredIds()) { const a = areaOf(Qby(id).topic); counts[a] = (counts[a] || 0) + 1; }
  return counts;
}
function renderWeights() {
  const step = S.prioStep, counts = areaCounts();
  const areas = AREAS.filter(a => counts[a.id] && (step === 0 || a.id !== S.prio[0]));
  const options = areas.map(a => ({ id: a.id, label: a[lang], icon: a.icon,
    sub: [t("prioCount")(counts[a.id]), ...(a.topics.length > 1 ? a.topics.filter(tp => D.topics[tp]).map(tp => D.topics[tp][lang]) : [])].join(" · ") }));
  options.push({ id: "", label: step === 0 ? t("prioEqual") : t("prioNone"), sub: "" });
  const card = $("#prioCard");
  setHue(card, "star");
  $("#prioSegs").innerHTML = segmentsHtml(2, step, i => (i < step ? "done" : ""));
  $("#prioPill").innerHTML = pill("star", t("prioPill")(step + 1));
  $("#prioNum").textContent = `×${step === 0 ? "2" : lang === "et" ? "1,5" : "1.5"}`;
  $("#prioQ").textContent = t("prioQ")[step];
  $("#prioHint").innerHTML = t("prioHint")[step];
  $("#prioCounter").textContent = t("counter")(step + 1, 2);
  const cur = S.prio[step];
  $("#prioOpts").innerHTML = options.map((o, i) => {
    const sel = cur === o.id;
    return `<button class="opt${sel ? " sel" : ""}" data-prio="${o.id}" aria-pressed="${sel}">
      <span class="letter">${LETTERS[i]}</span><span class="otext">${o.icon ? `<span class="oicon">${icon(o.icon, 15)}</span>` : ""}${esc(o.label)}${o.sub ? `<small>${esc(o.sub)}</small>` : ""}</span><span class="radio"></span></button>`;
  }).join("");
  $("#prioBack").textContent = t("back");
  $("#prioSkip").textContent = t("skip");
  enter(card);
}
function choosePrio(id) {
  if (busy) return;
  const step = S.prioStep;
  S.prio = [...S.prio.slice(0, step), id];
  for (const b of $$("#prioOpts .opt")) {
    const on = b.dataset.prio === id;
    b.classList.toggle("sel", on);
    b.setAttribute("aria-pressed", on);
  }
  persist();
  advance(() => {
    if (step === 0 && id) { S.prioStep = 1; persist(); renderWeights(); }
    else finishPrio();
  }, $("#prioCard"));
}
function finishPrio() {
  S.prio = S.prio.filter(Boolean);
  persist();
  if (startTieBreak()) return;
  show("results");
  renderResults();
}

// How differently two parties voted on a statement, counting only votes both took part in:
// 2 = opposite directions on at least one vote, 1 = one of them split, 0 = same direction.
function voteGap(q, a, b) {
  let gap = 0;
  for (const bl of q.ballots) {
    const r = D.ballotParty[q.id + "|" + bl.uuid];
    if (r[a] && r[b]) gap = Math.max(gap, Math.abs(direction(r[a].pos) - direction(r[b].pos)));
  }
  return gap;
}
// number of statements on which two parties voted in opposite directions
const pairOpposite = (a, b) => ((D.pairOpp ||= {})[[a, b].sort().join("|")] ??= D.questions.filter(q => voteGap(q, a, b) === 2).length);
const nearTie = rows => rows.length > 1 && rows[0].score - rows[1].score < CLOSE;

// Tie-breakers: if the top two parties are less than CLOSE apart (after priorities), ask up to
// TIEBREAK_MAX extra statements on which those two voted differently in the same vote, opposite
// directions first. The quiz never says which parties are level. Checked with real MPs in
// scripts/check_balance.py: without the TIEBREAK_MIN_PAIR rule, Reform MPs lost out every time.
function tieBreakCandidate() {
  if (S.tb.length >= TIEBREAK_MAX) return null;
  const rows = partyRows();
  if (!nearTie(rows)) return null;
  const [a, b] = [rows[0].code, rows[1].code];
  if (pairOpposite(a, b) < TIEBREAK_MIN_PAIR) return null;
  const pool = D.questions.filter(q => !S.qset.includes(q.id))
    .map(q => ({ id: q.id, d: voteGap(q, a, b) }))
    .filter(x => x.d > 0);
  const best = pool.filter(x => x.d === Math.max(...pool.map(y => y.d)));
  return best.length ? best[Math.floor(Math.random() * best.length)].id : null;
}
function startTieBreak() {
  const id = tieBreakCandidate();
  if (!id) return false;
  S.variant[id] = pickVariant(Qby(id));
  S.qset.push(id);
  S.tb.push(id);
  S.idx = S.qset.length - 1;
  persist();
  show("quiz");
  renderQuestion();
  return true;
}

// ---------- results ----------

function partyChip(code) {
  if (!code || code === "IND") return `<span class="chip" style="background:#666b76">${code === "IND" ? t("ind") : t("noParty")}</span>`;
  const p = D.parties[code];
  return `<span class="chip" style="background:${p.color};color:${code === "REF" || code === "ISA" ? "#1b1d22" : "#fff"}">${p.short}</span>`;
}
// today's party if known; otherwise the faction, or "no party" for non-affiliated MPs
const mpParty = m => (m.party && D.parties[m.party] ? m.party : m.faction === "IND" ? null : m.faction);

const partyRows = () => parties().map(code => ({ code, ...partyMatch(code) }))
  .filter(r => r.score != null).sort((a, b) => b.score - a.score);

function renderResults() {
  const answered = answeredIds().length;
  const rows = partyRows();
  const remaining = D.questions.length - S.qset.length;
  const tie = nearTie(rows);
  const sameVoters = tie && pairOpposite(rows[0].code, rows[1].code) < TIEBREAK_MIN_PAIR;
  const top = rows[0] && D.parties[rows[0].code];
  $("#heroCard").style.setProperty("--edge", top ? top.color : "");
  $("#heroCard").innerHTML = `
    <span class="pill">${pill("check", t("heroPill"))}</span>
    ${top ? `<p class="kicker">${t("heroKicker")}</p>
    <div class="hero-top"><h1><span class="pdot" style="background:${top.color}"></span>${esc(top.name)}</h1><span class="big">${pct(rows[0].score)}%</span></div>` : ""}
    ${tie ? `<p class="close-note">${t("close")(D.parties[rows[0].code].short, D.parties[rows[1].code].short)}${sameVoters ? ` ${t("sameVoters")(pairOpposite(rows[0].code, rows[1].code))}` : ""}</p>` : ""}
    <p class="fine">${t("answeredNote")(answered, S.qset.length)}${S.tb.length ? ` ${t("tbNote")(S.tb.length)}` : ""}</p>
    ${remaining ? `<div class="callout"><span>${t("moreHint")(D.questions.length)}</span><button class="primary" id="more">${t("more")(Math.min(15, remaining))}</button></div>` : ""}`;

  $("#partiesPill").innerHTML = pill("chart", t("partiesTitle"));
  $("#parties").innerHTML = rows.map((r, i) => {
    const p = D.parties[r.code];
    return `<button class="party" data-party="${r.code}"><span class="rank">${i + 1}</span><span class="name"><i style="background:${p.color}"></i>${p.short}</span>
      <div class="track"><div class="fill" style="width:${(r.score * 100).toFixed(1)}%;background:${p.color}"></div></div>
      <span class="pct">${pct(r.score)}%</span></button>`;
  }).join("");
  // the closest party may be one that is not running; say so instead of hiding it in the list below
  const absent = PARTY_ORDER.filter(c => scored(c) && !runs(c)).map(c => ({ c, s: partyMatch(c).score })).filter(x => rows[0] && x.s >= rows[0].score);
  $("#closeNote").hidden = !absent.length;
  $("#closeNote").textContent = absent.map(x => t("notRunningTop")(D.parties[x.c].name, pct(x.s))).join(" ");
  // every party in the party register: the ones without a place in the ranking say why
  const unclear = c => (D.running[c] === "unclear" ? ` ${t("runUnclear")}` : "");
  const others = [
    ...PARTY_ORDER.filter(c => scored(c) && !runs(c)).map(c => ({ name: D.parties[c].name, why: t("notRunning")(pct(partyMatch(c).score ?? 0.5)) })),
    ...(D.smallParties || []).map(c => ({ name: D.parties[c].name, why: t("fewMPsReason")(D.partySize[c]) + unclear(c) })),
    ...Object.entries(D.noVoteParties).map(([c, p]) => ({ name: p.name, why: t("noRecordReason") + unclear(c) })),
  ];
  $("#otherParties").innerHTML = others.length ? `<details><summary class="fine">${t("othersTitle")(others.length)}</summary>
    <ul>${others.map(o => `<li><span class="odot"></span><span><b>${esc(o.name)}</b><small>${o.why}</small></span></li>`).join("")}</ul>
    <p class="fine">${t("othersSource")(D.membershipDate || "–")}</p></details>` : "";
  renderFunding(rows.map(r => r.code));
  const prio = S.prio.map((a, i) => `${i + 1}. ${esc(AREAS.find(x => x.id === a)[lang])} (×${String(PRIO_WEIGHTS[i]).replace(".", lang === "et" ? "," : ".")})`);
  $("#topicsLine").innerHTML = `${icon("star", 13)} ${t("topicsChosen")}: ${prio.length ? prio.join(", ") : t("noTopics")}`;

  $("#axesPill").innerHTML = pill("compass", t("axesTitle"));
  $("#areasPill").innerHTML = pill("grid", t("areasTitle"));
  $("#mpPill").innerHTML = pill("person", t("mpTitle"));
  $("#candPill").innerHTML = pill("democracy", t("candTitle"));
  $("#breakdownPill").innerHTML = pill("list", t("breakdown"));
  renderAxes();
  renderAreas(rows.map(r => r.code));
  renderCandidates();
  renderMPs();
  renderBreakdown();
}

// Parties are placed using only the statements you answered on that axis, so you are compared on equal terms.
// Dots closer than CLUSTER_GAP share one spot and one label ("Reform · E200"); labels that would collide
// are stacked into rows above the line.
const CLUSTER_GAP = 3, LANE_PX = 16;
function renderAxes() {
  const width = ($("#axes").clientWidth || 600) - 40;
  $("#axes").innerHTML = D.axes.map(ax => {
    const key = AXIS_STYLE[ax.id] || "star";
    const qs = D.questions.filter(q => q.axis === ax.id && S.qset.includes(q.id) && S.answers[q.id] != null);
    const labels = lang === "en" ? ax.en : [ax.left, ax.right];
    const head = `<span class="pill">${pill(key, esc(ax.title[lang]))}</span><p class="axis-desc">${esc(ax.desc[lang])}</p>
      <div class="labels"><span>← ${labels[0]}</span><span>${labels[1]} →</span></div>`;
    const wrap = inner => `<div class="card edge axis" style="--h:${HUES[key]}">${head}${inner}</div>`;
    if (!qs.length) return wrap(`<div class="na">${t("notEnough")}</div>`);
    const basis = `<details class="fine"><summary>${t("axisBasis")(qs.length)}</summary><ul>${qs.map(q =>
      `<li>${esc(text(q))} – <b>${answerLabel(S.answers[q.id])}</b></li>`).join("")}</ul></details>`;

    const toPct = v => ((v + 1) / 2) * 100;
    const missing = [];
    const items = parties().map(code => {
      const v = qs.filter(q => D.partyPos[q.id][code] != null).map(q => D.partyPos[q.id][code] * q.pole);
      if (!v.length) { missing.push(D.parties[code].short); return null; }
      return { x: toPct(mean(v)), name: D.parties[code].short, color: D.parties[code].color };
    }).filter(Boolean);
    items.push({ x: toPct(mean(qs.map(q => ans(q.id) * q.pole))), name: t("you"), color: "var(--ink)", you: true });
    items.sort((a, b) => a.x - b.x);

    const clusters = [];
    for (const it of items) {
      const c = clusters[clusters.length - 1];
      if (c && it.x - c.items[c.items.length - 1].x < CLUSTER_GAP) c.items.push(it);
      else clusters.push({ items: [it] });
    }
    const lanes = [];
    for (const c of clusters) {
      c.x = mean(c.items.map(i => i.x));
      c.label = c.items.map(i => i.name).join(" · ");
      const w = ((c.label.length * 6.6 + 10) / width) * 100;
      c.lx = Math.min(Math.max(c.x, w / 2), 100 - w / 2);
      let lane = 0;
      while ((lanes[lane] || []).some(([a, b]) => c.lx - w / 2 < b && c.lx + w / 2 > a)) lane++;
      (lanes[lane] ||= []).push([c.lx - w / 2, c.lx + w / 2]);
      c.lane = lane;
    }
    const marks = clusters.map(c => {
      const you = c.items.some(i => i.you);
      const dots = c.items.map(i => `<i class="${i.you ? "me" : ""}" style="background:${i.color}" title="${esc(i.name)}"></i>`).join("");
      return `<span class="dots${you ? " you" : ""}" style="left:${c.x}%">${dots}</span>
        <span class="lbl${you ? " you" : ""}" style="left:${c.lx}%;bottom:${30 + c.lane * LANE_PX}px">${esc(c.label)}</span>`;
    }).join("");
    return wrap(`<div class="line" style="height:${34 + lanes.length * LANE_PX}px">${marks}</div>
      ${missing.length ? `<p class="fine">${t("axisNoData")(missing.join(", "))}</p>` : ""}${basis}`);
  }).join("");
}

// Match per priority area, so people see where they agree with a party and where not.
function renderAreas(order) {
  $("#areas").innerHTML = AREAS.map(a => {
    const ids = answeredIds().filter(id => areaOf(Qby(id).topic) === a.id && S.answers[id] !== 0);
    if (!ids.length) return "";
    const cells = order.map(code => ({ code, ...match(id => D.partyPos[id][code], ids, { noRecord: true }) })).filter(r => r.score != null);
    if (!cells.length) return "";
    const best = Math.max(...cells.map(c => c.score));
    return `<div class="area" style="--h:${HUES[a.icon]}">
      <div class="area-head"><span class="pill">${pill(a.icon, esc(a[lang]))}</span><span class="fine">${t("prioCount")(ids.length)}</span></div>
      <div class="cells">${cells.map(c => {
        const v = pct(c.score), tone = v >= 50 ? "var(--agree)" : "var(--disagree)", mix = Math.round(Math.abs(v - 50) * 1.4);
        return `<span class="cell${c.score === best ? " best" : ""}" style="--tone:${tone};--mix:${mix}%" title="${esc(D.parties[c.code].name)}"><b>${D.parties[c.code].short}</b>${v}%</span>`;
      }).join("")}</div></div>`;
  }).join("");
}

// A person's position: their own vote, or their party's where they have none. Scoring people only on
// their own votes made those with few votes land anywhere (see scripts/check_candidates.py).
const candidateOf = uuid => D.candidates.candidates.find(c => c.uuid === uuid);
const personParty = m => candidateOf(m.uuid)?.party || mpParty(m);
const personPos = (uuid, party) => id => D.mpPos[id][uuid] ?? D.partyPos[id][party] ?? null;
const countedIds = () => answeredIds().filter(id => S.answers[id] !== 0);
function personMatch(uuid, party) {
  const ids = countedIds();
  return { score: match(personPos(uuid, party), S.qset, { noRecord: true }).score, own: ids.filter(id => D.mpPos[id][uuid] != null).length, of: ids.length };
}
const photo = m => (m?.photo ? `<img src="${m.photo}" alt="" loading="lazy">` : `<span class="ph"></span>`);

// factions of other parties the person has sat in; explains why someone's votes differ from their party's
const formerly = (m, party) => {
  const f = [...new Set(m.factionHistory.map(h => h.f))].filter(x => x !== "IND" && x !== party && D.parties[x]);
  return f.length ? ` · ${t("formerly")(f.map(x => D.parties[x].short).join(", "))}` : "";
};
function personButton({ m, score, own, of }, sub, party) {
  return `<li><button data-mp="${m.uuid}">${photo(m)}
    <span class="who"><b>${esc(m.name)}</b><small>${sub}${t("ownVotes")(own, of)}${formerly(m, party)}</small></span>
    <span class="score">${pct(score)}%</span></button></li>`;
}

function renderMPs() {
  const activeOnly = $("#activeOnly").checked;
  $("#mps").innerHTML = D.members.filter(m => !activeOnly || m.active)
    .map(m => ({ m, ...personMatch(m.uuid, personParty(m)) }))
    .filter(r => r.score != null && r.own >= Math.max(3, Math.ceil(r.of * MIN_MP_OVERLAP)))
    .sort((a, b) => b.score - a.score || b.own - a.own).slice(0, 10)
    .map(r => {
      const c = candidateOf(r.m.uuid);
      return personButton(r, `${partyChip(personParty(r.m))} ${c ? `${esc(t("runsIn")(D.districts[c.d - 1]))} · ` : ""}`, personParty(r.m));
    }).join("");
}

// Every running party in the chosen district, best match first, with the candidates announced so far.
function renderCandidates() {
  const sel = $("#district"), chosen = +(store.get("hk-district") || 0);
  sel.innerHTML = `<option value="0">${t("candPick")}</option>` + D.districts.map((d, i) => `<option value="${i + 1}"${chosen === i + 1 ? " selected" : ""}>${i + 1}. ${esc(d)}</option>`).join("");
  $("#candStamp").textContent = t("candStamp")(D.candidates.asOf);
  if (!chosen) { $("#cands").innerHTML = `<p class="fine">${t("candEmpty")}</p>`; return; }
  const here = D.candidates.candidates.filter(c => c.d === chosen);
  const ranked = partyRows().map(r => ({ code: r.code, score: r.score }));
  const rest = Object.keys(D.running).filter(c => runs(c) && !ranked.some(r => r.code === c) && here.some(x => x.party === c)).map(code => ({ code, score: null }));
  $("#cands").innerHTML = [...ranked, ...rest].map(({ code, score }) => {
    const p = D.parties[code] || D.noVoteParties[code];
    const list = here.filter(c => c.party === code).sort((a, b) => b.lead - a.lead);
    const badge = c => (c.lead ? `<span class="lead">${t("lead")}</span>` : "");
    const rows = list.filter(c => c.uuid).map(c => ({ c, m: D.members.find(m => m.uuid === c.uuid), ...personMatch(c.uuid, code) })).filter(r => r.own > 0)
      .sort((a, b) => b.score - a.score || b.own - a.own);
    const others = list.filter(c => !rows.some(r => r.c === c));
    const src = [...new Set(list.map(c => c.src))].map(k => `<a href="${D.candidates.sources[k][1]}" target="_blank" rel="noopener">${esc(D.candidates.sources[k][0])}</a>`).join(", ");
    return `<section class="cparty"><div class="cp-head"><span class="pdot" style="background:${p.color || "var(--neutral)"}"></span><b>${esc(p.name)}</b>${score == null ? "" : `<span class="score">${pct(score)}%</span>`}</div>
      <p class="fine">${list.length ? `${t("candCount")(list.length)} · ${t("candSource")}: ${src}` : t("candNone")}</p>
      ${rows.length ? `<ol class="mps">${rows.map(r => personButton(r, badge(r.c), code)).join("")}</ol>` : ""}
      ${others.length ? `<p class="fine cp-others">${score == null ? t("candNoResult") : t("candParty")(pct(score))} ${others.map(c => `<span>${esc(c.name)}${badge(c)}</span>`).join(", ")}</p>` : ""}
    </section>`;
  }).join("");
}

// ---------- party funding (information only, never part of the score) ----------

const MONEY = ["state", "donations", "loans", "other"];
function money(code) {
  const i = D.funding.parties[code].income;
  const m = { state: i.state || 0, donations: (i.donations || 0) + (i.inkind || 0), loans: i.loans || 0, other: (i.fees || 0) + (i.assets || 0) + (i.own || 0) };
  return { ...m, total: MONEY.reduce((s, k) => s + m[k], 0) };
}
const eur = x => `${new Intl.NumberFormat(lang === "et" ? "et-EE" : "en-GB", { maximumFractionDigits: 0 }).format(x)} €`;
const mln = x => `${new Intl.NumberFormat(lang === "et" ? "et-EE" : "en-GB", { minimumFractionDigits: 1, maximumFractionDigits: 1 }).format(x / 1e6)} ${t("mln")} €`;
// "2023, 1. kvartal" -> "Q1 2023" in English
const quarter = q => (lang === "et" ? q : q.replace(/^(\d+), (\d)\. kvartal$/, "Q$2 $1"));
const moneyBar = (m, max) => `<span class="mbar" style="width:${(m.total / max) * 100}%">${MONEY.filter(k => m[k] > 0).map(k =>
  `<i class="m-${k}" style="flex-grow:${m[k]}" title="${t("moneyCats")[k]}: ${eur(m[k])}"></i>`).join("")}</span>`;
const moneyKey = () => `<p class="mkey">${MONEY.map(k => `<span><i class="m-${k}"></i>${t("moneyCats")[k]}</span>`).join("")}</p>`;

function renderFunding(order) {
  const rows = [...order, ...Object.keys(D.noVoteParties).filter(c => runs(c) && money(c).total >= 5e5)].map(code => ({ code, m: money(code) }));
  const max = Math.max(...rows.map(r => r.m.total)), open = $("#funding").open;
  $("#funding").innerHTML = `<summary>${t("moneyTitle")}</summary>
    <p>${t("moneyLede")(quarter(D.funding.from), quarter(D.funding.to))}</p>${moneyKey()}
    <div class="mrows">${rows.map(({ code, m }) => `<span class="mname">${(D.parties[code] || D.noVoteParties[code]).short}</span><span class="mtrack">${moneyBar(m, max)}</span><span class="mtotal">${mln(m.total)}</span>`).join("")}</div>
    <p>${t("moneySource")}</p>`;
  $("#funding").open = open;
}
function fundingHtml(code) {
  const m = money(code), f = D.funding.parties[code];
  return `<details class="more-about fine party-money"><summary>${t("moneyTitle")}</summary>
    <p>${t("moneyLede")(quarter(D.funding.from), quarter(D.funding.to))}</p><span class="mtrack">${moneyBar(m, m.total)}</span>
    <ul class="mlist">${MONEY.filter(k => m[k] > 0).map(k => `<li><i class="m-${k}"></i>${t("moneyCats")[k]}<b>${eur(m[k])}</b></li>`).join("")}</ul>
    <p><b>${t("moneyTop")}</b> · ${t("moneyDonors")(f.donors)}</p>
    ${f.top.length ? `<ul class="mlist">${f.top.map(d => `<li>${esc(d.name)}<b>${eur(d.amount)}</b></li>`).join("")}</ul>` : `<p>${t("moneyNoTop")}</p>`}
    <p>${t("moneySource")}</p></details>`;
}

// Read-only: answers are given in the quiz, not edited here.
function renderBreakdown() {
  $("#breakdown").innerHTML = S.qset.map(id => {
    const q = Qby(id), a = S.answers[id];
    const ansCls = a == null ? "a-skip" : a > 0 ? "a-yes" : a < 0 ? "a-no" : "a-neutral";
    const chips = parties().filter(c => D.partyPos[id][c] != null).map(code => {
      const [lbl, cls] = posLabel(shown(id, D.partyPos[id][code]), D.partyShare[id][code]);
      return `<span class="pp"><b>${D.parties[code].short}</b><span class="${cls}">${lbl}</span></span>`;
    }).join("");
    return `<div class="card edge bq" style="--h:${HUES[q.topic] ?? 210}">
      <div class="bq-head"><span class="pill">${pill(q.topic, esc(D.topics[q.topic][lang]))}</span>${weightOf(id) > 1 ? `<span class="prio-star">${icon("star", 13)}×${String(weightOf(id)).replace(".", lang === "et" ? "," : ".")}</span>` : ""}</div>
      <div class="st">${esc(text(q))}</div>
      <div class="your"><span class="lbl">${t("yourAnswer")}:</span> <span class="ans ${ansCls}">${answerLabel(a)}</span></div>
      <div class="row">${chips}</div>
      <details><summary class="fine">${t("howVoted")}</summary><div class="infopanel">${votesHtml(q)}</div></details>
    </div>`;
  }).join("");
}

// ---------- detail modal ----------

function answerLabel(a) { return a == null ? t("skipped") : t("answers")[ANSWER_VALUES.indexOf(a)]; }

// Rows compare in the direction of the wording the person saw.
// own(id) is false where a person has no vote and their party's position stands in: those rows come last
// and are labelled as the party's
function comparisonRows(posOf, detailOf, own = () => true, person = false) {
  const ids = S.qset.filter(id => S.answers[id] != null);
  return [...ids.filter(own), ...ids.filter(id => !own(id))].map(id => {
    const q = Qby(id), a = S.answers[id], p = shown(id, posOf(id));
    let [lbl, cls] = posLabel(p, null);
    if (person && own(id) && cls === "pos-mixed") lbl = t("noSide"); // one person cannot be "split"
    const diff = p == null ? null : Math.abs(a - p);
    const rowCls = diff == null ? "" : diff <= 0.5 ? "match" : diff >= 1.25 ? "clash" : "";
    return `<div class="cmp ${rowCls}">
      <span class="q">${esc(text(q))}${weightOf(id) > 1 ? " ★" : ""}</span>
      <span><span class="lbl">${t("yourAnswer")}</span><br><span class="val">${answerLabel(a)}</span></span>
      <span><span class="lbl">${t(own(id) ? "theirPos" : "partyPos")}</span><br><span class="val ${cls}">${lbl}</span></span>
      <span class="detail">${detailOf(q)}</span></div>`;
  }).join("");
}

function openMP(uuid) {
  const m = D.members.find(x => x.uuid === uuid);
  const c = candidateOf(uuid), code = personParty(m), r = personMatch(uuid, code);
  // skip the few days at the start of the term before factions were formed, and same-day hand-overs
  const days = h => ((h.to ? new Date(h.to) : new Date()) - new Date(h.from)) / 864e5;
  const hist = m.factionHistory.filter(h => !(h.f === "IND" && days(h) < 30) && h.from !== h.to)
    .map(h => `${h.f === "IND" ? t("ind") : D.parties[h.f]?.short || h.f} ${h.from}–${h.to || t("now")}`).join(", ");
  const party = m.party && D.parties[m.party]
    ? `${esc(D.parties[m.party].name)}${m.partyJoined ? ` (${t("since")(m.partyJoined)})` : ""}`
    : t("noPartyLong");
  openSheet(210, `<div class="who">${m.photo ? `<img src="${m.photo}" alt="">` : `<span class="ph"></span>`}
    <div><b>${esc(m.name)} · ${r.score == null ? "–" : pct(r.score) + "%"}</b>
    <small>${partyChip(code)} ${c ? `${esc(t("runsIn")(D.districts[c.d - 1]))} · ` : ""}${t("ownVotes")(r.own, r.of)}</small>
    <small>${t("partyNow")}: ${party}</small>
    <small>${t("factionHistory")}: ${esc(hist)} · <a href="${m.url}" target="_blank" rel="noopener">riigikogu.ee</a></small></div></div>`,
    comparisonRows(personPos(uuid, code), q => D.mpPos[q.id][uuid] == null ? t("filled") : q.ballots.map(b => {
      const x = D.ballots[b.uuid], v = x.votes[uuid];
      return `${x.date} ${esc(x.note || x.title)}: <b>${v ? t("dec")[v[0]] || v[0] : t("dec").PUUDUB}</b>`;
    }).join(" · "), id => D.mpPos[id][uuid] != null, true), code && D.parties[code] ? D.parties[code].color : "");
}

function openParty(code) {
  const p = D.parties[code];
  const r = partyMatch(code);
  openSheet(210, `<div><b>${p.name} · ${pct(r.score)}%</b><small>${t("partyNote")} ${t("mpsBasis")(D.partyMPs[code]?.size || 0)}</small></div>`,
    fundingHtml(code) + comparisonRows(id => D.partyPos[id][code], q => q.ballots.map(b => {
      const x = D.ballots[b.uuid], br = D.ballotParty[q.id + "|" + b.uuid][code];
      const [lbl] = posLabel(br ? br.pos * sign(q.id) : null, br?.share);
      return `${x.date} ${esc(x.note || x.title)}: <b>${lbl}</b>`;
    }).join(" · ")), p.color);
}

// ---------- methodology ----------

function renderMethod() {
  const nv = Object.values(D.noVoteParties).map(p => p.name).join(", ");
  const small = (D.smallParties || []).map(c => D.parties[c].name).join(", ");
  const et = `
    <h1>Metoodika</h1>
    <p>Hääletuskaart võrdleb sinu vastuseid Riigikogu XIII, XIV ja XV koosseisu (2015–2026) tegelike hääletustega. Iga väide on seotud ühe või mitme hääletusega ning iga hääletuse juures on kirjas, kas väitega nõustuja oleks hääletanud poolt või vastu. Iga hääletuse juures näed ka Riigikogu ametlikku eelnõu kokkuvõtet, algatajat ja menetluse seisu.</p>
    <h2>Testi pikkus ja sõnastus</h2>
    <p>Kiire test (15 väidet) ja tavaline test (30 väidet) valivad väited kõigist ${D.questions.length}-st nii, et kaetud oleks võimalikult palju teemasid. Eelistatakse väiteid, mille puhul erakonnad on erinevalt hääletanud. Valik on juhuslik, seega järgmisel korral on väited osaliselt teised. Põhjalik test sisaldab kõiki väiteid.</p>
    <p>Igal väitel on kaks sõnastust, millest test valib juhuslikult ühe. Ühe erandiga (nõusolekuseadus) on teine sõnastus esimese vastand (nt „Automaks peaks jääma kehtima“ / „Automaks tuleks kaotada“); sellisel juhul pööratakse vastus arvutamisel ümber. Nii ei mõjuta tulemust see, kas inimene kipub väidetega pigem nõustuma. Vastupidiseks sõnastuseks on kasutatud ainult täpset vastandit, millel pole kolmandat võimalust.</p>
    <h2>Kuidas hääli loetakse</h2>
    <ul>
      <li>Poolt = +1, vastu = −1, erapooletu = 0 (väite suunas pööratult).</li>
      <li>Kohal olnud, kuid mitte hääletanud saadik = 0 ehk seisukohta ei võtnud. See arvestatakse keskmisesse, nii et kui suur osa erakonna saadikutest hääletusest kõrvale jäi, nõrgeneb ka erakonna seisukoht.</li>
      <li>Erand: opositsiooni otsuse eelnõude puhul jääb koalitsioon tavaliselt saali, kuid ei hääleta – selline eelnõu ei saa ilma poolthäälteta läbi minna. Nende hääletuste juures (märgitud) loetakse mittehääletamine vastuhääleks.</li>
      <li>Puudujad ei lähe arvesse.</li>
      <li>Erakonna seisukoht on tema <em>praeguste liikmete</em> keskmine hääl. Saadiku hääl läheb erakonnale, kuhu ta erakonnaregistri järgi praegu kuulub, ka siis, kui ta hääletas omal ajal teise erakonna fraktsioonis. Nii näitab tulemus, kuidas on hääletanud inimesed, kes täna erakonda kuuluvad ja kelle poolt saab 2027. aastal hääletada. Saadik, kes ei kuulu praegu ühtegi erakonda, läheb arvesse selle erakonnaga, kelle fraktsioonis ta hääletamise ajal oli. Kui alla kolmandiku kohal olnud saadikutest seisukoha võttis, on tulemuses märge „enamik ei hääletanud“.</li>
      <li>Erakonna seisukoht loetakse ainult suuna järgi: poolt (+1), vastu (−1) või lõhenenud (0), kui keskmine jääb −0,33 ja +0,33 vahele – samad sildid, mida näed tulemuste lehel.</li>
      <li>Kattuvus näitab, kas erakond hääletas sinuga samas suunas, kaalutuna sellega, kui kindlalt sa vastasid: Σ(vastus × suund) / Σ|vastus|, teisendatuna skaalale 0–100%. 100% = erakond hääletas alati sinuga samas suunas, 0% = alati vastupidi, 50% = lõhenenud või seisukohta pole. Vastus „neutraalne / ei tea“ tulemust ei mõjuta.</li>
      <li>Kui ükski erakonna praegustest liikmetest pole väitega seotud hääletustel osalenud (nt enamik Eesti 200 liikmeid tuli Riigikokku alles 2023), loetakse see väide erakonna jaoks „seisukohta pole“ ehk 50%. Muidu hinnataks uut erakonda ainult osa väidete põhjal, mis annaks talle eelise. </li>
      <li>Kuidas valemit kontrolliti: Riigikogu liikmed „vastasid“ testile oma tegelike häältega ja vaatasime, kas tulemuse tipus on nende enda erakond (saadikut ennast erakonna seisukohta ei arvestatud). Varasem valem arvestas ka seda, kui ühtselt erakond hääletas, ning hindas uut erakonda vähemate väidete põhjal; see soosis ühtselt hääletavaid ja uusi erakondi. Täpsed tulemused on lähtekoodi juures (scripts/check_balance.py). Kui sinu vaated on eri teemades segased, jäävad tulemused paratamatult lähedale.</li>
      <li>Eelnõu tagasilükkamise hääletus loeb poole kaaluga, sest selle vastu hääletamine tähendab ainult eelnõu menetlusse jätmist, mitte selle sisu toetamist.</li>
      <li>Varasemate Riigikogu koosseisude hääletused loevad väiksema kaaluga (XV: 1, XIV: 0,75, XIII: 0,5), sest erakonnad ja nende inimesed muutuvad ajas. Vanemad hääletused aitavad eristada vaateid koalitsioonirollist: XIV koosseisus olid valitsuses ka Keskerakond, EKRE ja Isamaa.</li>
      <li>Testi lõpus valitud kõige olulisema valdkonna väited loevad kahekordselt ja teisena valitud valdkonna väited 1,5-kordselt.</li>
      <li>Lisaväited: kui kaks esimest erakonda jäävad üksteisest alla 4 protsendipunkti kaugusele, küsitakse kuni ${TIEBREAK_MAX} lisaväidet teemadel, kus need kaks erakonda samal hääletusel erinevalt hääletasid. Test ei ütle, millised erakonnad on võrdsed. Lisaväiteid ei küsita erakondade puhul, kes hääletasid vastupidi vähem kui ${TIEBREAK_MIN_PAIR} väite puhul: nii vähesed erinevused tulevad sageli eri aegade hääletustest ja eksitaksid. Sellisel juhul on tulemuses selgitus, et hääletused neid ei erista.</li>
      <li>Teemade joonistel paigutatakse erakonnad ainult nende väidete põhjal, millele sina vastasid, et võrdlus oleks samadel alustel.</li>
    </ul>
    <h2>Neutraalsus</h2>
    <p>Väite selgituses („Mida see tähendab?“) kirjeldatakse ainult küsimuse sisu ja seda, mida nõustumine või mittenõustumine tähendab – seal ei mainita erakondi ega seda, kes midagi ette pani, et see ei mõjutaks vastuseid. Kes mida algatas ja kuidas erakonnad hääletasid, näed tulemuste lehel. Selgituses on ka lingid eelnõude lehtedele Riigikogu kodulehel.</p>
    <h2>Erakonda vahetanud saadikud ja väikesed erakonnad</h2>
    <p>Riigikogu kodu- ja töökorra seaduse (§ 40) järgi saavad fraktsiooni kuuluda ainult sama erakonna nimekirjast valitud saadikud. Seega jääb erakonda vahetanud saadik Riigikogus „fraktsioonituks“, kuigi ta kuulub mõnda teise erakonda. Saadikute praegune erakond on võetud äriregistri erakonnaliikmete nimekirjadest (seisuga ${D.membershipDate || "–"}), sobitades nime ja sünnikuupäeva järgi; alles hoitakse ainult Riigikogu liikmete vasted.</p>
    <p>Erakond, mille liikmetest on 2015–2026 Riigikogus hääletanud vähem kui ${FEW_MPS} inimest, eraldi tulemust ei saa: nii väheste häälte põhjal oleks tulemus juhuslik (simulatsioonis tõmbas see muidu sarnaste erakondade toetajaid enda poole). Nende liikmete hääled loetakse erakonnale, kelle fraktsioonis nad hääletamise ajal olid.${small ? ` Praegu puudutab see erakonda ${small}.` : ""} ${nv ? `Järgmistel erakondadel pole ühtegi liiget, kes oleks 2015–2026 Riigikogus hääletanud, seega nende kohta tulemust ei ole: ${nv}.` : ""}</p>
    <h2>Kes 2027. aastal kandideerivad</h2>
    <p>Pingereas on ainult erakonnad, kes valimistel osalevad. Eesti 200 volikogu otsustas detsembris 2026, et erakond ei kandideeri, seega näidatakse tema kattuvust ainult teiste erakondade loetelus.</p>
    <p>Kandidaadid on seni võetud erakondade enda teadetest ja uudistest (allikas on iga erakonna juures, seisuga ${D.candidates.asOf}). Kandidaat seostatakse tema Riigikogu hääletustega nime järgi. Väite puhul loeb kandidaadi enda hääl; kui seda pole, siis selle erakonna seisukoht, kelle nimekirjas ta kandideerib. Kontrollisime seda nii, et peitsime osa pikaaegsete saadikute häältest: kui teada oli ainult veerand häältest, eksis ainult oma häälte põhjal arvutatud tulemus keskmiselt 12 protsendipunkti, erakonnaga täiendatud tulemus 4–5 punkti. Kui ametlikud nimekirjad on registreeritud (hiljemalt 26. jaanuaril 2027), asendame nendega praeguse loetelu.</p>
    <h2>Erakondade raha</h2>
    <p>Erakondade tulud ja annetajad on võetud Erakondade Rahastamise Järelevalve Komisjoni avaandmetest (${quarter(D.funding.from)} kuni ${quarter(D.funding.to)}). Need on taustinfo ega mõjuta ühtegi tulemust.</p>
    <h2>Piirangud</h2>
    <ul>
      <li>Eestis hääletatakse tugeva fraktsioonidistsipliiniga. Hääled peegeldavad sageli koalitsiooni- ja opositsioonirolli, mitte ainult vaateid. Koalitsioonid (riigieelarvete ja peaministri volituste hääletuste järgi): Kesk + EKRE + Isamaa (2019–2021), Reform + Kesk (2021–2022), Reform + Isamaa + SDE (2022–2023), Reform + E200 + SDE (2023–2025), Reform + E200 (alates 2025).</li>
      <li>Eelnõu tagasilükkamise vastu hääletamine tähendab, et saadik lubas eelnõul menetluses edasi minna, mitte tingimata seda, et ta eelnõu sisu toetab.</li>
      <li>Väidete sõnastus ning telgede jaotus on toimetuslikud valikud; need on avalikud ja kõigile kontrollitavad.</li>
    </ul>
    <h2>Privaatsus</h2>
    <p>Kõik arvutused tehakse sinu brauseris. Vastused salvestatakse ainult sinu seadmesse (localStorage).</p>
    <h2>Andmed</h2>
    <p>Riigikogu avaandmed, api.riigikogu.ee, litsents CC BY-SA 3.0. Andmed seisuga ${D.generated}. Erakondade liikmed: äriregistri erakonnaliikmete nimekirjad (ariregister.rik.ee), seisuga ${D.membershipDate || "–"}.</p>`;
  const en = `
    <h1>Methodology</h1>
    <p>Hääletuskaart compares your answers with actual votes of the XIII, XIV and XV Riigikogu (2015–2026). Each statement is tied to one or more votes, and for each vote we record whether someone who agrees would have voted for or against. Each vote also shows the official bill summary, initiator and status.</p>
    <h2>Test length and wording</h2>
    <p>The quick (15) and standard (30) tests pick statements from all ${D.questions.length} so that as many topics as possible are covered, preferring statements where parties voted differently. The pick is random, so a retake gives a partly different set. The thorough test includes every statement.</p>
    <p>Every statement has two wordings, and the test picks one at random. With one exception (the consent law), the second wording is the opposite of the first (e.g. "The car tax should stay in place" / "The car tax should be abolished"); the answer is then reversed in the calculation. This way a tendency to agree with statements does not affect the result. Opposite wordings are used only where they are the exact opposite with no third option.</p>
    <h2>How votes are counted</h2>
    <ul>
      <li>For = +1, against = −1, abstain = 0 (flipped to the statement's direction).</li>
      <li>Present but not voting = 0, i.e. no position. It counts in the average, so if many of a party's MPs sat a vote out, its position weakens.</li>
      <li>Exception: on opposition motions the coalition usually stays in the chamber but does not vote – such a motion cannot pass without votes for. On those (flagged) votes, not voting counts as against.</li>
      <li>Absent MPs are not counted.</li>
      <li>A party's position is the average vote of its <em>current members</em>. An MP's vote counts for the party they belong to today according to the party register, even if they voted in another party's faction at the time. So the result shows how the people who are in the party today – and whom you can vote for in 2027 – actually voted. MPs who are in no party today count for the faction they were in when they voted. If fewer than a third of present MPs took a position, the result says "mostly did not vote".</li>
      <li>A party's position counts only by its direction: for (+1), against (−1), or split (0) when the average is between −0.33 and +0.33 – the same labels you see on the results page.</li>
      <li>The match shows whether the party voted your way, weighted by how firmly you answered: Σ(answer × direction) / Σ|answer|, mapped to 0–100%. 100% = the party always voted your way, 0% = always the opposite, 50% = split or no position. "Neutral / don't know" answers do not affect the result.</li>
      <li>If none of a party's current members took part in the votes behind a statement (e.g. most Eesti 200 members entered parliament only in 2023), the statement counts as "no position", i.e. 50%, for that party. Otherwise a new party would be judged on only part of the statements, which gives it an edge.</li>
      <li>How the formula was checked: MPs "took" the test with their own real votes, and we checked whether their own party came out on top (each MP was left out of their party's position). The previous formula also counted how uniformly a party voted and judged a new party on fewer statements; this favoured uniform and new parties. Exact figures are in the source code (scripts/check_balance.py). If your views are mixed across topics, results will still be close – that is honest.</li>
      <li>Motions to reject a bill count half, because voting against one only lets the bill proceed; it does not mean supporting its content.</li>
      <li>Votes from earlier parliaments count less (XV: 1, XIV: 0.75, XIII: 0.5), since parties and their people change. Older votes help separate views from coalition roles: in the XIV parliament Keskerakond, EKRE and Isamaa were also in government.</li>
      <li>Statements in the area you pick as most important count double, and in the second area 1.5 times.</li>
      <li>Extra statements: if the top two parties are less than 4 points apart, you get up to ${TIEBREAK_MAX} extra statements on issues where those two voted differently in the same vote. The test does not say which parties are level. Parties that voted in opposite directions on fewer than ${TIEBREAK_MIN_PAIR} statements get no extra statements: so few differences often come from votes in different periods and would mislead. The result then explains that their votes cannot tell them apart.</li>
      <li>On the axes, parties are placed using only the statements you answered, so the comparison is on equal terms.</li>
    </ul>
    <h2>Neutrality</h2>
    <p>The explanation ("What does this mean?") describes only the issue and what agreeing or disagreeing means – it never names parties or who proposed what, so it does not steer your answers. Who proposed what and how parties voted is shown on the results page. The explanation also links to the bills on the Riigikogu website.</p>
    <h2>MPs who switched party, and small parties</h2>
    <p>Under the Riigikogu Rules of Procedure Act (§ 40), a faction can only include MPs elected from that party's list. So an MP who switches party stays "non-affiliated" in parliament, even though they belong to another party. MPs' current party comes from the party membership lists in the Estonian Business Register (as of ${D.membershipDate || "–"}), matched by name and date of birth; only matches with MPs are kept.</p>
    <p>A party with fewer than ${FEW_MPS} members who voted in the Riigikogu in 2015–2026 gets no result of its own: so few votes would make the result random (in simulations it pulled supporters of similar parties towards it). Those members' votes count for the faction they were in at the time.${small ? ` This currently applies to ${small}.` : ""} ${nv ? `These parties have no members who voted in the Riigikogu in 2015–2026, so there is no result for them: ${nv}.` : ""}</p>
    <h2>Who is running in 2027</h2>
    <p>Only parties that are running are ranked. The council of Eesti 200 decided in December 2026 not to run, so its match is shown only in the list of other parties.</p>
    <p>For now, candidates come from the parties' own announcements and news reports (the source is given for each party, as of ${D.candidates.asOf}). Candidates are linked to their Riigikogu votes by name. On each statement the candidate's own vote counts; if there is none, the position of the party on whose list they are running. We checked this by hiding part of long-serving MPs' votes: with only a quarter of the votes known, a score based on own votes alone was off by 12 points on average, and the score filled in from the party by 4–5. Once the official lists are registered (by 26 January 2027) they will replace the current list.</p>
    <h2>Party funding</h2>
    <p>Party income and donors come from the open data of the Political Parties Financing Surveillance Committee (${quarter(D.funding.from)} to ${quarter(D.funding.to)}). They are background information and do not affect any result.</p>
    <h2>Limitations</h2>
    <ul>
      <li>Estonian factions vote with strong discipline, so votes often reflect coalition vs. opposition roles. Coalitions (from budget and prime-minister mandate votes): Kesk + EKRE + Isamaa (2019–2021), Reform + Kesk (2021–2022), Reform + Isamaa + SDE (2022–2023), Reform + E200 + SDE (2023–2025), Reform + E200 (since 2025).</li>
      <li>Voting against a motion to reject a bill means letting it proceed, not necessarily supporting its content.</li>
      <li>Statement wording and axis assignment are editorial choices; they are public and open to checking.</li>
    </ul>
    <h2>Privacy</h2>
    <p>All computation happens in your browser. Answers are stored only on your device (localStorage).</p>
    <h2>Data</h2>
    <p>Riigikogu open data, api.riigikogu.ee, licence CC BY-SA 3.0. Data as of ${D.generated}. Party members: party membership lists of the Estonian Business Register (ariregister.rik.ee), as of ${D.membershipDate || "–"}.</p>`;
  $("#method").innerHTML = `<div class="card">${lang === "en" ? en : et}<p><button class="ghost" data-go="intro">← ${lang === "en" ? "Back" : "Tagasi"}</button></p></div>`;
}

// ---------- wiring ----------

async function init() {
  const response = await fetch("data.json?v=11");
  if (!response.ok) throw new Error(`data.json: ${response.status}`);
  D = await response.json();
  computePositions();
  const saved = store.get("hk-state");
  // older saved tests had no wording variants (= main wording) and starred topics instead of priorities
  // until 20 December 2026 the second wording of these meant the same as the first; it is now the opposite,
  // so answers to it are kept under the first wording
  if (saved?.variant && saved.v !== STATE_VERSION) {
    for (const id of REWORDED) if (saved.variant[id]) saved.variant[id] = 0;
    saved.v = STATE_VERSION;
  }
  if (saved?.qset?.every(id => Qby(id))) S = { ...freshState(), ...saved, variant: saved.variant || {}, prio: saved.prio || [], tb: saved.tb || [] };
  lang = store.get("hk-lang") || "et";

  document.addEventListener("click", e => {
    const el = e.target.closest("[data-mode],[data-answer],[data-prio],[data-party],[data-mp],[data-go],[data-lang],#resumeBtn,#infobtn,#back,#skip,#prioBack,#prioSkip,#restart,#more,#modalClose");
    if (!el) return;
    if (el.dataset.mode) return startMode(el.dataset.mode);
    if (el.dataset.answer) return answer(ANSWER_VALUES[+el.dataset.answer]);
    if (el.dataset.prio !== undefined) return choosePrio(el.dataset.prio);
    if (el.dataset.party) return openParty(el.dataset.party);
    if (el.dataset.mp) return openMP(el.dataset.mp);
    if (el.dataset.go) { e.preventDefault(); show(el.dataset.go); return render(); }
    if (el.dataset.lang) { lang = el.dataset.lang; store.set("hk-lang", lang); return applyLang(); }
    switch (el.id) {
      case "resumeBtn": {
        const firstOpen = S.qset.findIndex(id => !(id in S.answers));
        if (firstOpen === -1) { show("results"); renderResults(); } else { S.idx = firstOpen; show("quiz"); renderQuestion(); }
        return;
      }
      case "infobtn": return openInfo(Qby(S.qset[S.idx]));
      case "back": return back();
      case "skip": if (busy) return; S.answers[S.qset[S.idx]] = null; persist(); return advance(next);
      case "prioBack":
        if (busy) return;
        if (S.prioStep > 0) { S.prioStep--; persist(); return renderWeights(); }
        S.idx = S.qset.length - 1; persist(); show("quiz"); return renderQuestion();
      case "prioSkip":
        if (busy) return;
        if (S.prioStep === 0) S.prio = [];
        return finishPrio();
      case "restart": S = freshState(); persist(); show("intro"); return renderIntro();
      case "more": {
        const extra = pickQuestions(15, new Set(S.qset));
        S.idx = S.qset.length; S.qset.push(...extra); persist(); show("quiz"); return renderQuestion();
      }
      case "modalClose": return $("#modal").close();
    }
  });
  document.addEventListener("change", e => {
    if (e.target.id === "activeOnly") renderMPs();
    if (e.target.id === "district") { store.set("hk-district", +e.target.value); renderCandidates(); }
  });
  document.addEventListener("keydown", e => {
    if ($("#modal").open || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.("input,select,textarea")) return;
    const k = e.key.toLowerCase();
    if (!$("#quiz").hidden) {
      const i = k >= "1" && k <= "5" ? +k - 1 : "abcde".indexOf(k);
      if (i >= 0 && k.length === 1) answer(ANSWER_VALUES[i]);
      else if (k === "i") openInfo(Qby(S.qset[S.idx]));
      else if (k === "backspace" || k === "arrowleft") back();
    } else if (!$("#weights").hidden) {
      const opts = $$("#prioOpts .opt");
      const i = k >= "1" && k <= "9" ? +k - 1 : LETTERS.toLowerCase().indexOf(k);
      if (k.length === 1 && i >= 0 && opts[i]) choosePrio(opts[i].dataset.prio);
    }
  });
  $("#modal").addEventListener("click", e => { if (e.target === $("#modal")) $("#modal").close(); });
  let resizeTimer;
  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
      if (!$("#quiz").hidden) fitStatementBox();
      if (!$("#results").hidden) renderAxes();
    }, 150);
  });

  applyLang();
}
init().catch(err => {
  console.error(err);
  if (D) return; // the data is here, so the page is usable: do not replace it
  $("#introPill").textContent = "Andmeid ei õnnestunud laadida / Could not load the data";
  $("#modes").innerHTML = `<button class="primary" onclick="location.reload()">Proovi uuesti / Try again</button>`;
});
