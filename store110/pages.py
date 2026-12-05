# Store text for version 1.1.0 with build 130 (five more typing languages):
#   - four new store pages: Indonesian, Swedish, Norwegian, Danish
#   - the eleven existing pages: the language line of the description, "10" to "15" in the
#     promotional text, and What's New with a line for the new languages
# Written by the assistant, not checked by native speakers. No device or company names, no prices.
#   python3 pages.py      -> listing110.json (checked against the store's limits)
import json, os, re, sys
sys.path.insert(0, '/home/claude/wk/banners129')
from whatsnew import W as WHATSNEW_129

HERE = os.path.dirname(os.path.abspath(__file__))
LIMITS = {'name': 30, 'subtitle': 30, 'keywords': 100, 'promo': 170, 'whatsnew': 4000, 'description': 4000}
BANNED = re.compile(r'apple|iphone|ipad|\bios\b|app store|\bmac\b|[$€£]|android|google|gboard|swiftkey', re.I)

# ------------------------------------------------------------------ the four new pages
NEW = {}

NEW['Indonesian'] = dict(
    name='WideKeys: Keyboard Baris Angka',
    subtitle='Tombol lebar, angka di atas',
    keywords='papan ketik,besar,nomor,numerik,tema,font,huruf,warna,geser,emoji,clipboard,arab,kustom,jempol',
    promo='Ponsel hebat layak dapat keyboard hebat. Angka selalu di atas, tombol pas untuk jempol, pencarian emoji, dan 60 tampilan. Ketik geser dalam 15 bahasa.',
    whatsnew='''Tampilan baru, luar dan dalam.

• Ikon app baru dan desain biru yang segar di seluruh app.
• Lima bahasa ketik baru: Indonesia, Filipino, Swedia, Norwegia, dan Denmark.
• Tampilan keyboard baru, "WideKeys": tombol mutiara di atas biru, gratis untuk semua. Ada di Appearance.
• Intro baru saat app dibuka.
• Kalibrasi ketikan lebih mudah ditemukan: ketik empat baris pendek sekali saja, lalu sentuhan yang nyaris meleset dihitung sebagai tombol yang kamu maksud.
• Panduan awal yang lebih jelas, dengan bantuan beralih ke WideKeys untuk pertama kali.
• Appearance: tombol Save menonjol saat ada perubahan yang belum disimpan, dan tiap bagian terbuka dari atas.
• Perbaikan kecil.''',
    description='''WideKeys adalah keyboard untuk kamu yang sering mengetik angka dan ingin tombol yang pas di jempol. Gratis diunduh dan gratis dipakai, tanpa iklan dan tanpa batas waktu. WideKeys Plus, pembelian satu kali, menambah warna, riwayat clipboard, dan lainnya (ditandai "Plus" di bawah).

ANGKA SELALU DI ATAS
• Baris angka lengkap di atas huruf, di halaman huruf dan di kedua halaman simbol
• Tahan angka untuk pecahan dan pangkat
• Mau keyboard yang lebih pendek? Matikan baris angka dan tahan tombol baris atas untuk angkanya

TOMBOL YANG PAS
• Keyboard terbuka dengan ukuran yang paling pas untuk ponsel atau tabletmu, tegak maupun mendatar
• Atau atur sendiri: tinggi tombol, jarak, ukuran dan ketebalan huruf
• Ubah ukuran langsung dari keyboard: lebih sempit, ke satu sisi, atau dinaikkan
• Tata letak satu tangan, dan tata letak terbelah saat layar lebar
• Kalibrasi ketikan: ketik empat baris pendek, lalu sentuhan yang nyaris meleset dihitung sebagai tombol yang kamu maksud

KETIK DENGAN CARAMU
• Tahan tombol untuk simbol di sudutnya; tahan terus untuk huruf beraksen dan lainnya
• Ketik geser
• Koreksi otomatis untuk tiap bahasa; satu kali hapus mengembalikan kata aslimu
• Memperbaiki spasi yang terlewat di antara dua kata
• Saran kata berikutnya, saran emoji, dan hitung cepat: ketik 12×45= dan hasilnya muncul
• Tahan spasi untuk menggerakkan kursor seperti trackpad, ke samping dan antarbaris
• Kotak email dan alamat web mendapat tombol @, .com, dan /; kotak angka mendapat papan angka besar
• Tiga tampilan: pengaturanmu sendiri, Clean (hanya tombol), atau Full (semua alat aktif)
• Bahasa Indonesia, Inggris, Arab, Polandia, Spanyol, Prancis, Jerman, Italia, Portugis, Belanda, Turki, Filipino, Swedia, Norwegia, dan Denmark; ganti bahasa dengan menggeser spasi. Gratis: dua bahasa pilihanmu; Plus: semua bahasa sekaligus

JADIKAN MILIKMU
• Light dan Dark yang mengikuti ponselmu, tujuh set warna (WideKeys, Snow White, Pure Black, Sky, Blush, Navy, dan Teal), efek ketuk Ripple, dan pop-up tombol
• Plus: 51 set warna lagi, pastel dan solid, dari Sage Mist dan Glacier Blue sampai Burgundy, Midnight, dan Black & Gold
• Plus: buat sendiri: warna apa pun untuk latar, tombol, huruf, dan aksen, atau fotomu sendiri sebagai latar
• Plus: efek ketuk Halo dan Particles, dengan warna, ukuran, dan kekuatan apa pun
• Plus: bentuk tombol, dari kotak sampai bulat penuh, dan posisi simbol kecil
• Plus: huruf rounded, serif, atau typewriter di tombol
• Plus: lima suara tombol (Click, Tick, Switch, Drop, Glass)
• Plus: baris atasmu sendiri berisi simbol atau emoji favorit
• Lihat setiap perubahan di pratinjau langsung keyboardmu, dan coba tampilan atau pengaturan Plus apa pun di sana sebelum membeli

PINTASAN
• Emoji dengan yang sering kamu pakai di depan, dan pencarian emoji berdasarkan nama
• Plus: salin dan tempel di atas tombol, dengan riwayat clipboard dan sematan
• Plus: frasa cepat: balasan andalanmu dalam satu ketukan
• Plus: pintasan teks: ketik "almt" dan dapatkan alamat lengkapmu
• Plus: bilah alatmu sendiri: pilih dan susun alat di atas tombol

WIDEKEYS PLUS
Sekali bayar, bukan langganan. Pulihkan gratis di ponsel atau tabletmu yang lain dengan akun yang sama. Semua yang di atas tanpa tanda "Plus" tetap gratis.

PRIVASI SEJAK AWAL
WideKeys tidak punya kode internet, akun, iklan, maupun pelacakan. Apa yang kamu ketik tidak pernah meninggalkan ponselmu. Sesi pribadi menjeda semua pembelajaran, dan kamu bisa melihat serta menghapus kata yang dipelajari WideKeys kapan saja. Statistik ketikan menghitung tombol, bukan apa yang kamu tulis. "Izinkan Akses Penuh" bersifat opsional dan hanya mengaktifkan getaran, suara, alat clipboard, serta pemakaian warna dan pengaturanmu dari app.

Menu app ini berbahasa Inggris.

App ini berisi keyboard kustom. Setelah memasang, tambahkan di Pengaturan → Umum → Papan Ketik → Papan Ketik.''')

NEW['Swedish'] = dict(
    name='WideKeys: Brett tangentbord',
    subtitle='Stora tangenter och sifferrad',
    keywords='siffror,nummer,numerisk,teman,typsnitt,färger,svep,emoji,urklipp,arabiska,anpassa,tumme,keyboard',
    promo='En bra telefon förtjänar ett bra tangentbord. Siffror alltid överst, tangenter som passar tummarna, emojisök och 60 utseenden. Svepskrift på 15 språk.',
    whatsnew='''Ett nytt utseende, inifrån och ut.

• Ny appikon och en fräsch blå design i hela appen.
• Fem nya skrivspråk: svenska, norska, danska, indonesiska och filippinska.
• Ett nytt tangentbordsutseende, "WideKeys": pärlvita tangenter på blått, gratis för alla. Du hittar det under Appearance.
• Ett nytt intro när appen öppnas.
• Skrivkalibreringen är lättare att hitta: skriv fyra korta rader en gång, så räknas nästan-träffar som den tangent du menade.
• En tydligare guide vid första starten, med hjälp att byta till WideKeys första gången.
• Appearance: knappen Save syns tydligt när du har osparade ändringar, och varje avsnitt öppnas från början.
• Mindre rättningar.''',
    description='''WideKeys är ett tangentbord för dig som skriver mycket siffror och vill ha tangenter som passar tummarna. Gratis att hämta och gratis att skriva med, utan reklam och utan tidsgräns. WideKeys Plus, ett engångsköp, ger färger, urklippshistorik och mer (märkt "Plus" nedan).

SIFFRORNA ALLTID ÖVERST
• En hel sifferrad ovanför bokstäverna, på bokstavssidan och på båda symbolsidorna
• Håll på en siffra för bråk och upphöjda tecken
• Vill du ha ett lägre tangentbord? Stäng av raden och håll på en tangent i översta raden för dess siffra

TANGENTER SOM PASSAR
• Tangentbordet öppnas i den storlek som passar din telefon eller surfplatta bäst, stående och liggande
• Eller ställ in själv: tangenthöjd, avstånd, bokstavsstorlek och fetstil
• Ändra storlek direkt på tangentbordet: smalare, åt ena sidan eller upplyft
• Enhandslayout, och delad layout när skärmen är bred
• Skrivkalibrering: skriv fyra korta rader, så räknas nästan-träffar som den tangent du menade

SKRIV PÅ DITT SÄTT
• Håll på en tangent för symbolen i hörnet; håll kvar för å, ä, ö, accenter och mer
• Svepskrift
• Autokorrigering för varje språk; ett tryck på radera ger tillbaka ditt eget ord
• Lagar ett missat mellanslag mellan två ord
• Förslag på nästa ord, emojiförslag och snabb matte: skriv 12×45= så visas svaret
• Håll på mellanslag för att flytta markören som på en styrplatta, i sidled och mellan rader
• Rutor för e-post och webbadresser får tangenterna @, .com och /; sifferrutor får en stor sifferplatta
• Tre vyer: din egen, Clean (bara tangenterna) eller Full (alla verktyg)
• Svenska, engelska, arabiska, polska, spanska, franska, tyska, italienska, portugisiska, nederländska, turkiska, indonesiska, filippinska, norska och danska; byt genom att svepa över mellanslaget. Gratis: två valfria språk; Plus: alla språk samtidigt

GÖR DET TILL DITT
• Light och Dark som följer telefonen, sju färguppsättningar (WideKeys, Snow White, Pure Black, Sky, Blush, Navy och Teal), tryckeffekten Ripple och förstorad tangent vid tryck
• Plus: 51 färguppsättningar till, pastell och enfärgade, från Sage Mist och Glacier Blue till Burgundy, Midnight och Black & Gold
• Plus: gör din egen: valfri färg för bakgrund, tangenter, text och accent, eller ditt eget foto som bakgrund
• Plus: tryckeffekterna Halo och Particles, i valfri färg, storlek och styrka
• Plus: tangentform, från fyrkantig till helt rund, och var de små symbolerna sitter
• Plus: rundad, serif- eller skrivmaskinsstil på tangenterna
• Plus: fem tangentljud (Click, Tick, Switch, Drop, Glass)
• Plus: din egen översta rad med favoritsymboler eller emojier
• Se varje ändring i en liveförhandsvisning av ditt tangentbord, och prova vilket Plus-utseende eller vilken Plus-inställning som helst där innan du köper

GENVÄGAR
• Emojier med dina mest använda först, och emojisök på namn
• Plus: kopiera och klistra in ovanför tangenterna, med urklippshistorik och fästa poster
• Plus: snabbfraser: dina vanligaste svar med ett tryck
• Plus: textgenvägar: skriv "adr" och få hela din adress
• Plus: ditt eget verktygsfält: välj och ordna verktygen ovanför tangenterna

WIDEKEYS PLUS
En betalning, ingen prenumeration. Återställ köpet gratis på alla dina telefoner och surfplattor med samma konto. Allt ovan som inte är märkt "Plus" förblir gratis.

PRIVAT FRÅN GRUNDEN
WideKeys har ingen internetkod, inga konton, ingen reklam och ingen spårning. Det du skriver lämnar aldrig din telefon. En privat session pausar all inlärning, och du kan när som helst se och ta bort orden WideKeys har lärt sig. Skrivstatistiken räknar tangenter, aldrig vad du skrev. "Tillåt full åtkomst" är valfritt och slår bara på haptik, ljud, urklippsverktygen och användningen av dina färger och inställningar från appen.

Appens menyer är på engelska.

Appen innehåller ett eget tangentbord. Lägg till det efter installationen under Inställningar → Allmänt → Tangentbord → Tangentbord.''')

NEW['Norwegian'] = dict(
    name='WideKeys: Tastatur med tall',
    subtitle='Brede taster, tallrad øverst',
    keywords='siffer,nummer,numerisk,stort,store,temaer,fonter,farger,sveip,emoji,utklipp,arabisk,tilpass,keyboard',
    promo='En god telefon fortjener et godt tastatur. Tall alltid øverst, taster som passer tomlene, emojisøk og 60 utseender. Sveipeskriving på 15 språk.',
    whatsnew='''Et nytt utseende, innvendig og utvendig.

• Nytt appikon og et friskt blått design i hele appen.
• Fem nye skrivespråk: norsk, svensk, dansk, indonesisk og filippinsk.
• Et nytt tastaturutseende, «WideKeys»: perlehvite taster på blått, gratis for alle. Du finner det under Appearance.
• En ny intro når appen åpnes.
• Skrivekalibreringen er lettere å finne: skriv fire korte linjer én gang, så teller nesten-treff som tasten du mente.
• En tydeligere veiledning ved første oppstart, med hjelp til å bytte til WideKeys første gang.
• Appearance: Save-knappen skiller seg ut når du har ulagrede endringer, og hver del åpnes fra toppen.
• Mindre rettelser.''',
    description='''WideKeys er et tastatur for deg som skriver mye tall og vil ha taster som passer tomlene. Gratis å laste ned og gratis å skrive med, uten reklame og uten tidsgrense. WideKeys Plus, et engangskjøp, gir farger, utklippslogg og mer (merket «Plus» nedenfor).

TALLENE ALLTID ØVERST
• En hel tallrad over bokstavene, på bokstavsiden og på begge symbolsidene
• Hold på et tall for brøker og hevet skrift
• Vil du ha et lavere tastatur? Slå av raden og hold på en tast i øverste rad for tallet

TASTER SOM PASSER
• Tastaturet åpnes i størrelsen som passer telefonen eller nettbrettet ditt best, stående og liggende
• Eller still inn selv: tastehøyde, avstand, bokstavstørrelse og fet skrift
• Endre størrelse rett på tastaturet: smalere, til én side eller løftet opp
• Enhåndsoppsett, og delt oppsett når skjermen er bred
• Skrivekalibrering: skriv fire korte linjer, så teller nesten-treff som tasten du mente

SKRIV PÅ DIN MÅTE
• Hold på en tast for symbolet i hjørnet; hold videre for æ, ø, å, aksenter og mer
• Sveipeskriving
• Autokorrektur for hvert språk; ett trykk på slett gir deg ditt eget ord tilbake
• Retter et glemt mellomrom mellom to ord
• Forslag til neste ord, emojiforslag og rask regning: skriv 12×45= så vises svaret
• Hold på mellomromstasten for å flytte markøren som på en styreflate, sidelengs og mellom linjer
• Felt for e-post og nettadresser får tastene @, .com og /; tallfelt får et stort talltastatur
• Tre visninger: din egen, Clean (bare tastene) eller Full (alle verktøy)
• Norsk, engelsk, arabisk, polsk, spansk, fransk, tysk, italiensk, portugisisk, nederlandsk, tyrkisk, indonesisk, filippinsk, svensk og dansk; bytt ved å sveipe over mellomromstasten. Gratis: to valgfrie språk; Plus: alle språk samtidig

GJØR DET TIL DITT
• Light og Dark som følger telefonen, sju fargesett (WideKeys, Snow White, Pure Black, Sky, Blush, Navy og Teal), trykkeffekten Ripple og forstørret tast ved trykk
• Plus: 51 fargesett til, pastell og ensfargede, fra Sage Mist og Glacier Blue til Burgundy, Midnight og Black & Gold
• Plus: lag ditt eget: valgfri farge for bakgrunn, taster, tekst og aksent, eller ditt eget bilde som bakgrunn
• Plus: trykkeffektene Halo og Particles, i valgfri farge, størrelse og styrke
• Plus: tasteform, fra firkantet til helt rund, og hvor de små symbolene står
• Plus: avrundet, serif- eller skrivemaskinskrift på tastene
• Plus: fem tastelyder (Click, Tick, Switch, Drop, Glass)
• Plus: din egen øverste rad med favorittsymboler eller emojier
• Se hver endring i en direkte forhåndsvisning av tastaturet ditt, og prøv et hvilket som helst Plus-utseende eller en Plus-innstilling der før du kjøper

SNARVEIER
• Emojier med de du bruker mest først, og emojisøk på navn
• Plus: kopier og lim inn over tastene, med utklippslogg og festede oppføringer
• Plus: hurtigfraser: de vanligste svarene dine med ett trykk
• Plus: tekstsnarveier: skriv «adr» og få hele adressen din
• Plus: din egen verktøylinje: velg og ordne verktøyene over tastene

WIDEKEYS PLUS
Én betaling, ikke et abonnement. Gjenopprett kjøpet gratis på alle telefonene og nettbrettene dine med samme konto. Alt ovenfor som ikke er merket «Plus», forblir gratis.

PRIVAT FRA GRUNNEN AV
WideKeys har ingen internettkode, ingen kontoer, ingen reklame og ingen sporing. Det du skriver, forlater aldri telefonen din. En privat økt setter all læring på pause, og du kan når som helst se og fjerne ordene WideKeys har lært. Skrivestatistikken teller taster, aldri hva du skrev. «Tillat full tilgang» er valgfritt og slår bare på haptikk, lyder, utklippsverktøyene og bruken av fargene og innstillingene dine fra appen.

Menyene i appen er på engelsk.

Appen inneholder et eget tastatur. Legg det til etter installeringen under Innstillinger → Generelt → Tastatur → Tastaturer.''')

NEW['Danish'] = dict(
    name='WideKeys: Tastatur med tal',
    subtitle='Brede taster, talrække øverst',
    keywords='numre,nummer,numerisk,stort,temaer,skrifttyper,farver,swipe,emoji,udklip,arabisk,tilpas,keyboard',
    promo='En god telefon fortjener et godt tastatur. Tal altid øverst, taster der passer til tommelfingrene, emojisøgning og 60 udseender. Swipe-skrivning på 15 sprog.',
    whatsnew='''Et nyt udseende, indvendigt og udvendigt.

• Nyt appikon og et friskt blåt design i hele appen.
• Fem nye skrivesprog: dansk, svensk, norsk, indonesisk og filippinsk.
• Et nyt tastaturudseende, "WideKeys": perlehvide taster på blåt, gratis for alle. Du finder det under Appearance.
• En ny intro, når appen åbnes.
• Skrivekalibreringen er lettere at finde: skriv fire korte linjer én gang, så tæller næsten-ramte tryk som den tast, du mente.
• En tydeligere guide ved første start, med hjælp til at skifte til WideKeys første gang.
• Appearance: knappen Save træder frem, når du har ændringer, der ikke er gemt, og hvert afsnit åbner fra toppen.
• Mindre rettelser.''',
    description='''WideKeys er et tastatur til dig, der skriver mange tal og vil have taster, der passer til tommelfingrene. Gratis at hente og gratis at skrive med, uden reklamer og uden tidsbegrænsning. WideKeys Plus, et engangskøb, giver farver, udklipshistorik og mere (mærket "Plus" nedenfor).

TALLENE ALTID ØVERST
• En hel talrække over bogstaverne, på bogstavsiden og på begge symbolsider
• Hold på et tal for brøker og hævet skrift
• Vil du have et lavere tastatur? Slå rækken fra, og hold på en tast i øverste række for dens tal

TASTER, DER PASSER
• Tastaturet åbner i den størrelse, der passer bedst til din telefon eller tablet, lodret og vandret
• Eller indstil selv: tastehøjde, afstand, bogstavstørrelse og fed skrift
• Skift størrelse direkte på tastaturet: smallere, til den ene side eller løftet op
• Enhåndslayout, og delt layout, når skærmen er bred
• Skrivekalibrering: skriv fire korte linjer, så tæller næsten-ramte tryk som den tast, du mente

SKRIV PÅ DIN MÅDE
• Hold på en tast for symbolet i hjørnet; hold videre for æ, ø, å, accenter og mere
• Swipe-skrivning
• Autokorrektur for hvert sprog; ét tryk på slet giver dig dit eget ord tilbage
• Retter et glemt mellemrum mellem to ord
• Forslag til næste ord, emojiforslag og hurtig regning: skriv 12×45=, så vises svaret
• Hold på mellemrumstasten for at flytte markøren som på et pegefelt, sidelæns og mellem linjer
• Felter til e-mail og webadresser får tasterne @, .com og /; talfelter får et stort taltastatur
• Tre visninger: din egen, Clean (kun tasterne) eller Full (alle værktøjer)
• Dansk, engelsk, arabisk, polsk, spansk, fransk, tysk, italiensk, portugisisk, hollandsk, tyrkisk, indonesisk, filippinsk, svensk og norsk; skift ved at swipe hen over mellemrumstasten. Gratis: to valgfri sprog; Plus: alle sprog på én gang

GØR DET TIL DIT
• Light og Dark, der følger din telefon, syv farvesæt (WideKeys, Snow White, Pure Black, Sky, Blush, Navy og Teal), trykeffekten Ripple og forstørret tast ved tryk
• Plus: 51 farvesæt mere, pastel og ensfarvede, fra Sage Mist og Glacier Blue til Burgundy, Midnight og Black & Gold
• Plus: lav dit eget: valgfri farve til baggrund, taster, tekst og accent, eller dit eget foto som baggrund
• Plus: trykeffekterne Halo og Particles, i valgfri farve, størrelse og styrke
• Plus: tasteform, fra firkantet til helt rund, og hvor de små symboler sidder
• Plus: afrundet, serif- eller skrivemaskineskrift på tasterne
• Plus: fem tastelyde (Click, Tick, Switch, Drop, Glass)
• Plus: din egen øverste række med yndlingssymboler eller emojier
• Se hver ændring i en live forhåndsvisning af dit tastatur, og prøv et hvilket som helst Plus-udseende eller en Plus-indstilling dér, før du køber

GENVEJE
• Emojier med dine mest brugte først, og emojisøgning på navn
• Plus: kopiér og indsæt over tasterne, med udklipshistorik og fastgjorte poster
• Plus: hurtige fraser: dine faste svar med ét tryk
• Plus: tekstgenveje: skriv "adr" og få hele din adresse
• Plus: din egen værktøjslinje: vælg og arrangér værktøjerne over tasterne

WIDEKEYS PLUS
Én betaling, ikke et abonnement. Gendan købet gratis på alle dine telefoner og tablets med samme konto. Alt ovenfor, der ikke er mærket "Plus", forbliver gratis.

PRIVAT FRA BUNDEN
WideKeys har ingen internetkode, ingen konti, ingen reklamer og ingen sporing. Det, du skriver, forlader aldrig din telefon. En privat session sætter al læring på pause, og du kan når som helst se og fjerne de ord, WideKeys har lært. Skrivestatistikken tæller taster, aldrig hvad du skrev. "Tillad fuld adgang" er valgfrit og slår kun haptik, lyde, udklipsværktøjerne og brugen af dine farver og indstillinger fra appen til.

Appens menuer er på engelsk.

Appen indeholder et brugerdefineret tastatur. Tilføj det efter installationen under Indstillinger → Generelt → Tastatur → Tastaturer.''')

# ------------------------------------------------------------------ the eleven existing pages
# code: (description's language line as it stands, the new one, description length now)
LINE = {
 'en-US': ('• English, Arabic, Polish, Spanish, French, German, Italian, Portuguese, Dutch, Turkish, and English + Polish on one keyboard; switch by swiping the space bar. Free: any two languages; Plus: every language at once',
           '• English, Arabic, Polish, Spanish, French, German, Italian, Portuguese, Dutch, Turkish, Indonesian, Filipino, Swedish, Norwegian and Danish, and English + Polish on one keyboard; switch by swiping the space bar. Free: any two languages; Plus: every language at once', 3616),
 'ar-SA': ('والهولندية والتركية، والتبديل', 'والهولندية والتركية والإندونيسية والفلبينية والسويدية والنرويجية والدنماركية، والتبديل', 3217),
 'nl-NL': ('• Nederlands, Engels, Arabisch, Pools, Spaans, Frans, Duits, Italiaans, Portugees en Turks, en Engels + Pools op één toetsenbord; wissel door over de spatiebalk te vegen. Gratis: twee talen naar keuze; Plus: alle talen tegelijk',
           '• Nederlands, Engels, Arabisch, Pools, Spaans, Frans, Duits, Italiaans, Portugees, Turks, Indonesisch, Filipijns, Zweeds, Noors en Deens; wissel door over de spatiebalk te vegen. Gratis: twee talen naar keuze; Plus: alle talen tegelijk', 3961),
 'fr-FR': ("• Français, anglais, arabe, polonais, espagnol, allemand, italien, portugais, néerlandais et turc, et anglais + polonais sur un même clavier ; changez en balayant la barre d'espace. Gratuit : deux langues au choix ; Plus : toutes les langues à la fois",
           "• Français, anglais, arabe, polonais, espagnol, allemand, italien, portugais, néerlandais, turc, indonésien, filipino, suédois, norvégien et danois, et anglais + polonais sur un même clavier ; changez en balayant la barre d'espace. Gratuit : deux langues au choix ; Plus : toutes les langues à la fois", 3892),
 'de-DE': ('• Deutsch, Englisch, Arabisch, Polnisch, Spanisch, Französisch, Italienisch, Portugiesisch, Niederländisch und Türkisch sowie Englisch + Polnisch auf einer Tastatur; wechsle durch Wischen über die Leertaste. Kostenlos: zwei beliebige Sprachen; Plus: alle Sprachen zugleich',
           '• Deutsch, Englisch, Arabisch, Polnisch, Spanisch, Französisch, Italienisch, Portugiesisch, Niederländisch, Türkisch, Indonesisch, Filipino, Schwedisch, Norwegisch und Dänisch; wechsle durch Wischen über die Leertaste. Kostenlos: zwei beliebige Sprachen; Plus: alle zugleich', 3996),
 'it': ("• Italiano, inglese, arabo, polacco, spagnolo, francese, tedesco, portoghese, olandese e turco, e inglese + polacco su un'unica tastiera; cambia scorrendo sulla barra spaziatrice. Gratis: due lingue a scelta; Plus: tutte le lingue insieme",
        '• Italiano, inglese, arabo, polacco, spagnolo, francese, tedesco, portoghese, olandese, turco, indonesiano, filippino, svedese, norvegese e danese; cambia scorrendo sulla barra spaziatrice. Gratis: due lingue a scelta; Plus: tutte le lingue insieme', 3956),
 'pl': ('• Polski, angielski, arabski, hiszpański, francuski, niemiecki, włoski, portugalski, niderlandzki i turecki oraz angielski + polski na jednej klawiaturze; przełączaj, przesuwając palcem po spacji. Za darmo: dowolne dwa języki; Plus: wszystkie języki naraz',
        '• Polski, angielski, arabski, hiszpański, francuski, niemiecki, włoski, portugalski, niderlandzki, turecki, indonezyjski, filipiński, szwedzki, norweski i duński oraz angielski + polski na jednej klawiaturze; przełączaj, przesuwając palcem po spacji. Za darmo: dowolne dwa języki; Plus: wszystkie języki naraz', 3906),
 'pt-BR': ('• Português, inglês, árabe, polonês, espanhol, francês, alemão, italiano, holandês e turco, e inglês + polonês em um só teclado; troque deslizando na barra de espaço. Grátis: dois idiomas à sua escolha; Plus: todos os idiomas de uma vez',
           '• Português, inglês, árabe, polonês, espanhol, francês, alemão, italiano, holandês, turco, indonésio, filipino, sueco, norueguês e dinamarquês; troque deslizando na barra de espaço. Grátis: dois idiomas à escolha; Plus: todos de uma vez', 3998),
 'es-MX': ('• Español, inglés, árabe, polaco, francés, alemán, italiano, portugués, neerlandés y turco, e inglés + polaco en un mismo teclado; cambia deslizando la barra espaciadora. Gratis: dos idiomas a tu elección; Plus: todos los idiomas a la vez',
           '• Español, inglés, árabe, polaco, francés, alemán, italiano, portugués, neerlandés, turco, indonesio, filipino, sueco, noruego y danés; cambia deslizando la barra espaciadora. Gratis: dos idiomas a tu elección; Plus: todos los idiomas a la vez', 3971),
 'tr': ('• Türkçe, İngilizce, Arapça, Lehçe, İspanyolca, Fransızca, Almanca, İtalyanca, Portekizce ve Felemenkçe; ayrıca tek klavyede İngilizce + Lehçe; boşluk tuşunda kaydırarak geçin. Ücretsiz: dilediğiniz iki dil; Plus: tüm diller aynı anda',
        '• Türkçe, İngilizce, Arapça, Lehçe, İspanyolca, Fransızca, Almanca, İtalyanca, Portekizce, Felemenkçe, Endonezce, Filipince, İsveççe, Norveççe ve Danca; ayrıca tek klavyede İngilizce + Lehçe; boşluk tuşunda kaydırarak geçin. Ücretsiz: dilediğiniz iki dil; Plus: tüm diller aynı anda', 3885),
}
LINE['es-ES'] = (LINE['es-MX'][0], LINE['es-MX'][1], 3965)

# "…in 10 languages" in the promotional text: what stands there now, what goes in
PROMO = {
 'en-US': ('in 10 languages', 'in 15 languages'), 'ar-SA': ('بـ10 لغات', 'بـ15 لغة'), 'nl-NL': ('in 10 talen', 'in 15 talen'),
 'fr-FR': ('en 10 langues', 'en 15 langues'), 'de-DE': ('in 10 Sprachen', 'in 15 Sprachen'), 'it': ('in 10 lingue', 'in 15 lingue'),
 'pl': ('w 10 językach', 'w 15 językach'), 'pt-BR': ('em 10 idiomas', 'em 15 idiomas'), 'es-MX': ('en 10 idiomas', 'en 15 idiomas'),
 'es-ES': ('en 10 idiomas', 'en 15 idiomas'), 'tr': ('10 dilde', '15 dilde'),
}

# The line that joins What's New, after its first point
MORE = {
 'en-US': '• Five more typing languages: Indonesian, Filipino, Swedish, Norwegian and Danish.',
 'ar-SA': '• خمس لغات كتابة جديدة: الإندونيسية والفلبينية والسويدية والنرويجية والدنماركية.',
 'es-ES': '• Cinco idiomas más para escribir: indonesio, filipino, sueco, noruego y danés.',
 'fr-FR': '• Cinq nouvelles langues de saisie : indonésien, filipino, suédois, norvégien et danois.',
 'de-DE': '• Fünf weitere Schreibsprachen: Indonesisch, Filipino, Schwedisch, Norwegisch und Dänisch.',
 'it': '• Altre cinque lingue di scrittura: indonesiano, filippino, svedese, norvegese e danese.',
 'nl-NL': '• Vijf nieuwe typtalen: Indonesisch, Filipijns, Zweeds, Noors en Deens.',
 'pl': '• Pięć nowych języków pisania: indonezyjski, filipiński, szwedzki, norweski i duński.',
 'pt-BR': '• Mais cinco idiomas de digitação: indonésio, filipino, sueco, norueguês e dinamarquês.',
 'tr': '• Beş yeni yazma dili: Endonezce, Filipince, İsveççe, Norveççe ve Danca.',
}
MORE['es-MX'] = MORE['es-ES']

NOTES = ('Version 1.1.0 (build 130): a visual update and five more typing languages. A new app icon and a new blue design in the '
         'containing app; a new free keyboard look named "WideKeys" (Appearance → colour sets); a short intro animation when the app '
         'opens; typing calibration and the first-launch guide are easier to reach. The keyboard now also types Indonesian, Filipino, '
         'Swedish, Norwegian and Danish (Settings → Languages → Add language): the same keys, each language\'s letters on long-press, '
         'with word lists bundled in the keyboard (no network). Store pages are added in Indonesian, Swedish, Norwegian and Danish; '
         'the app\'s own menus stay in the ten languages they had. Nothing changes in the purchase, in Full Access or in what the '
         'keyboard extension does. The screenshots are new: every keyboard and app page in them is a capture of the app, and the '
         'three that show WideKeys Plus features (the colour sets, the key shape and the clipboard) carry a "WIDEKEYS PLUS" label. '
         'Both device families have been supported since 1.0.8.')


def build():
    problems, data = [], {'new': NEW, 'edit': {}, 'notes': NOTES}
    for locale, page in NEW.items():
        for field, text in page.items():
            if len(text) > LIMITS[field]: problems.append('%s %s: %d > %d' % (locale, field, len(text), LIMITS[field]))
            if BANNED.search(text): problems.append('%s %s: banned word "%s"' % (locale, field, BANNED.search(text).group(0)))
        words = re.findall(r'\w+', (page['name'] + ' ' + page['subtitle']).lower())
        again = [k for k in page['keywords'].lower().split(',') if k in words]
        if again: problems.append('%s keywords repeat the name or subtitle: %s' % (locale, again))
        assert len(page['description'].split('\n')) == 52, (locale, len(page['description'].split('\n')))
        print('%-11s name %2d  subtitle %2d  keywords %3d  promo %3d  new %3d  description %4d' % (
            locale, len(page['name']), len(page['subtitle']), len(page['keywords']), len(page['promo']), len(page['whatsnew']), len(page['description'])))
    for code, (old, new, now) in LINE.items():
        after = now - len(old) + len(new)
        text = WHATSNEW_129[code]
        lines = text.split('\n')
        first = [i for i, l in enumerate(lines) if l.startswith('•')][0]
        lines.insert(first + 1, MORE[code])
        whatsnew = '\n'.join(lines)
        data['edit'][code] = {'line': [old, new], 'promo': list(PROMO[code]), 'whatsnew': whatsnew}
        if after > 4000: problems.append('%s description would be %d' % (code, after))
        for text in (new, PROMO[code][1], whatsnew):
            if BANNED.search(text): problems.append('%s: banned word "%s"' % (code, BANNED.search(text).group(0)))
        print('%-6s description %d -> %d   what\'s new %d' % (code, now, after, len(whatsnew)))
    if BANNED.search(NOTES.replace('Full Access', '')): problems.append('notes: banned word')
    json.dump(data, open(os.path.join(HERE, 'listing110.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('problems:', problems or 0)
    return problems


if __name__ == '__main__':
    sys.exit(1 if build() else 0)
