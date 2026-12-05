# -*- coding: utf-8 -*-
"""Strony pod konkretne frazy wyszukiwane w Szczecinie.

Tylko po polsku i tylko w korzeniu serwisu: to sa zapytania zadawane po polsku
("manicure hybrydowy szczecin"), a konkurencja z miasta ma pod nie osobne
adresy z fraza w URL-u. Strona uslugi (usluga-<slug>.html) jest hubem
kategorii, te strony sa szczegolowymi galeziami — kazda o czym innym, zeby nie
konkurowaly ze soba o to samo zapytanie.

Pola:
  slug     — nazwa pliku bez .html (fraza w adresie)
  parent   — slug kategorii: cennik, galeria i link "wroc do kategorii"
  match    — fragmenty nazw pozycji z cennika, ktore maja trafic na strone
  h1/lead/title/desc/text/faq — tresc
"""

LANDINGS = [
 dict(
  slug="manicure-hybrydowy-szczecin", parent="manicure",
  h1="Manicure hybrydowy Szczecin",
  eyebrow="Dłonie · Centrum",
  title="Manicure hybrydowy Szczecin — cena {cena:Manicure hybrydowy} | BAD ANGEL",
  desc="Manicure hybrydowy w Szczecinie, aleja Wyzwolenia 5/10. Cena {cena:Manicure hybrydowy}, trwałość 3–4 tygodnie, pełna paleta kolorów. Salon z oceną {RATING}. Zapisy przez Instagram.",
  lead="Trwałość trzech tygodni i kolor, który nie schodzi przy zmywaniu naczyń",
  match=["hybryd", "lakier"],
  text=[
   "Manicure hybrydowy to najczęściej zamawiana usługa w naszym salonie w centrum Szczecina. Lakier hybrydowy utwardza się w lampie UV, dzięki czemu nie ściera się przy pracy, sprzątaniu ani na basenie — a przy tym pozostaje cienki i elastyczny, w odróżnieniu od żelu.",
   "Zaczynamy od opracowania płytki i skórek metodą kombinowaną. To etap, który decyduje o wszystkim: jeśli baza wejdzie na skórki albo na tłustą płytkę, hybryda odpryśnie w ciągu tygodnia niezależnie od tego, jak dobry jest lakier. Dlatego nie skracamy przygotowania nawet przy krótkich terminach.",
   "W palecie mamy pełny wachlarz kolorów, od nude i mlecznych odcieni po ciemne, mocne odcienie na jesień. Zdobienia, wzorki i efekty typu chrom czy kocie oko wyceniamy indywidualnie przy stanowisku — powiedz przy rezerwacji, że chcesz coś więcej niż jednolity kolor, a zarezerwujemy dodatkowy czas.",
   "Wizyta trwa około godziny i czterdziestu minut. Terminy schodzą zwykle z kilkudniowym wyprzedzeniem, a przed świętami i długimi weekendami znacznie szybciej — warto zarezerwować od razu przy poprzedniej wizycie.",
  ],
  faq=[
   ("Ile kosztuje manicure hybrydowy w Szczecinie?",
    "Manicure hybrydowy kosztuje u nas {cena:Manicure hybrydowy}. Ściągnięcie poprzedniej hybrydy lub żelu to osobna pozycja, {cena:Ściągnięcie hybrydy / żelu}. Ceny na tej stronie aktualizujemy razem z cennikiem salonu."),
   ("Ile trwa manicure hybrydowy?",
    "Około godziny i czterdziestu minut. Dłużej, jeśli dochodzi zdejmowanie poprzedniej hybrydy. Pierwsza wizyta bywa dłuższa, bo zaczynamy od oceny paznokci."),
   ("Czy hybryda niszczy paznokcie?",
    "Sama hybryda nie. Płytkę niszczy zdzieranie jej na sucho i zbyt agresywne spiłowywanie bazy. Zdejmujemy hybrydę acetonem albo frezem do warstwy bazowej, bez schodzenia w naturalny paznokieć."),
   ("Czy można zrobić hybrydę na krótkich paznokciach?",
    "Tak, hybryda dobrze wygląda na krótkiej płytce i jest wtedy najtrwalsza. Jeśli chcesz długość, wybierz przedłużanie paznokci, także na dual formach — to osobne pozycje w cenniku."),
  ]),

 dict(
  slug="paznokcie-zelowe-szczecin", parent="manicure",
  h1="Paznokcie żelowe i przedłużanie paznokci — Szczecin",
  eyebrow="Dłonie · Przedłużanie",
  title="Paznokcie żelowe Szczecin — przedłużanie od {cena:Przedłużanie paznokci długość 1-2} | BAD ANGEL",
  desc="Przedłużanie paznokci żelem i na dual formach w Szczecinie, długości od 1-2 do 8-9. Cena od {cena:Przedłużanie paznokci długość 1-2}. Salon BAD ANGEL, aleja Wyzwolenia 5/10, ocena {RATING}.",
  lead="Długość i kształt, których naturalna płytka nie utrzyma sama",
  match=["żel", "Przedłuż", "Odnowa", "Rekonstrukcja"],
  text=[
   "Przedłużanie paznokci robimy dwiema metodami: żelem na formie oraz na dual formach. Dual formy dają gładszy spód i szybszą pracę, żel na formie pozwala na większą kontrolę nad łukiem i sprawdza się przy nietypowych kształtach płytki. Metodę dobieramy do dłoni, nie odwrotnie.",
   "Długości opisujemy w skali: 1-2 to niewiele ponad opuszek, 4-5 to wyraźnie długi paznokieć, a 8-9 to długość pokazowa. Jeśli przedłużasz pierwszy raz, odradzamy zaczynanie od 3-4 i dłuższych: przez pierwszy tydzień trzeba na nowo nauczyć się pisać na klawiaturze i zapinać guziki. Większość osób zostaje przy długości 2-3.",
   "Odnowa żelowa to uzupełnienie stylizacji, którą już nosisz: opracowujemy odrost, wyrównujemy żel i kładziemy nowy kolor. W cenniku są dwa przedziały długości, 1-2 i 3-4.",
   "Uzupełnienia robimy co trzy, cztery tygodnie. Przy złamanym paznokciu nie trzeba czekać na termin całego kompletu — rekonstrukcja jednego paznokcia to krótka wizyta, którą zwykle udaje się wcisnąć w grafik w ciągu kilku dni.",
  ],
  faq=[
   ("Ile kosztuje przedłużanie paznokci w Szczecinie?",
    "Przedłużanie paznokci kosztuje od {cena:Przedłużanie paznokci długość 1-2} przy długości 1-2 do {cena:Przedłużanie paznokci długość 8-9} przy długości 8-9. Odnowa żelowa to {cena:Odnowa żelowa 1-2} przy długości 1-2 i {cena:Odnowa żelowa 3-4} przy 3-4. Pełny cennik z długościami znajdziesz na tej stronie."),
   ("Ile trzymają się paznokcie żelowe?",
    "Do uzupełnienia zwykle trzy, cztery tygodnie. Sam materiał wytrzymałby dłużej, ale odrost przy skórkach zaczyna być widoczny i zmienia się rozkład sił na płytce, przez co paznokieć łatwiej pęka."),
   ("Czym różni się żel od hybrydy?",
    "Hybryda to kolor — cienka warstwa, która nie dodaje wytrzymałości ani długości. Żel to materiał konstrukcyjny: buduje długość, wyrównuje płytkę i przenosi obciążenia. Na żelu i tak kładzie się na wierzch lakier hybrydowy."),
   ("Co zrobić, gdy paznokieć się złamie?",
    "Napisz do nas na Instagramie i umów się na rekonstrukcję paznokcia. To krótki zabieg za {cena:Rekonstrukcja paznokcia}, znacznie tańszy niż zdejmowanie i zakładanie całego kompletu."),
  ]),

 dict(
  slug="przedluzanie-rzes-szczecin", parent="rzesy",
  h1="Przedłużanie rzęs Szczecin",
  eyebrow="Spojrzenie · Objętości 1:1 – 1:6",
  title="Przedłużanie rzęs Szczecin — od {cena:Przedłużanie rzęs 1:1}, metody 1:1 do 1:6 | BAD ANGEL",
  desc="Przedłużanie rzęs w Szczecinie: objętości od 1:1 do 1:6, cena od {cena:Przedłużanie rzęs 1:1}, uzupełnienie {cena:Uzupełnienie rzęs (do 3 tygodni)}. Salon BAD ANGEL, aleja Wyzwolenia 5/10. Zapisy przez Instagram.",
  lead="Od efektu naturalnego po pełną objętość — dobrane do kształtu oka",
  match=["Przedłużanie rzęs", "Uzupełnienie", "Ściągnięcie"],
  text=[
   "Objętość opisuje, ile sztucznych rzęs stawiamy na jedną własną. Metoda 1:1 daje efekt, którego z bliska nie odróżnisz od gęstych własnych rzęs — to wybór osób, które chcą wyglądać na wyspane, a nie umalowane. Objętości 1:3 i wyższe budują wyraźną, ciemną linię przy nasadzie i zastępują codzienny makijaż oka.",
   "Przed pierwszą aplikacją oglądamy własne rzęsy. Cienka, osłabiona rzęsa nie udźwignie objętości 5:1 — będzie się zaginać i wypadać przedwcześnie, ciągnąc za sobą własną. W takiej sytuacji proponujemy niższą objętość albo laminację, i mówimy to przed zabiegiem, nie po nim.",
   "Aplikacja trwa około dwóch godzin. Leży się z zamkniętymi oczami, więc to jedna z niewielu usług, przy których można faktycznie odpocząć albo posłuchać podcastu. Soczewki kontaktowe trzeba zdjąć przed zabiegiem.",
   "Uzupełnienie ma sens do trzech tygodni od aplikacji. Po tym czasie własnych rzęs w cyklu wzrostu zostaje za mało, żeby dołożyć równomiernie, i taniej wychodzi zdjęcie kompletu i założenie nowego. Ściągnięcie rzęs po innej stylistce jest osobną, krótką usługą.",
  ],
  faq=[
   ("Ile kosztuje przedłużanie rzęs w Szczecinie?",
    "Metoda 1:1 to {cena:Przedłużanie rzęs 1:1}, 1:2 — {cena:Przedłużanie rzęs 1:2}, 1:3 — {cena:Przedłużanie rzęs 1:3}, 4:1 — {cena:Przedłużanie rzęs 4:1}, 5:1 — {cena:Przedłużanie rzęs 5:1}, 1:6 — {cena:Przedłużanie rzęs 1:6}. Uzupełnienie do trzech tygodni kosztuje {cena:Uzupełnienie rzęs (do 3 tygodni)}, a ściągnięcie rzęs po innej stylistce {cena:Ściągnięcie rzęs po innej stylistce}."),
   ("Którą objętość wybrać przy pierwszym razie?",
    "Zwykle 1:2 albo 1:3. To wyraźnie widać, ale nie jest to jeszcze efekt, przy którym znajomi pytają, czy coś sobie zrobiłaś. Do wyższych objętości łatwo przejść przy kolejnej wizycie."),
   ("Czy można malować rzęsy tuszem?",
    "Przedłużonych rzęs nie trzeba i nie warto malować. Tusz, zwłaszcza wodoodporny, skleja kępki i skraca żywotność kleju. Jeśli chcesz nadal używać tuszu, lepszym wyborem jest laminacja rzęs."),
   ("Co zrobić przed wizytą?",
    "Przyjdź bez makijażu oka i bez kremów tłustych na powiece, zdejmij soczewki. Kawę lepiej odpuścić — przy dwóch godzinach z zamkniętymi oczami pomaga, gdy powieka jest spokojna."),
  ]),

 dict(
  slug="laminacja-brwi-szczecin", parent="brwi",
  h1="Laminacja brwi Szczecin",
  eyebrow="Brwi · Laminacja z botoksem",
  title="Laminacja brwi Szczecin — {cena:Laminacja brwi + botox}, efekt na 4–6 tygodni | BAD ANGEL",
  desc="Laminacja brwi z botoksem w Szczecinie za {cena:Laminacja brwi + botox}, z koloryzacją i regulacją {cena:Koloryzacja brwi + laminacja + regulacja}. Efekt utrzymuje się 4–6 tygodni. Salon BAD ANGEL, aleja Wyzwolenia 5/10.",
  lead="Włoski ułożone w jednym kierunku przez sześć tygodni",
  match=["Laminacja", "Regulacja", "Koloryzacja brwi"],
  text=[
   "Laminacja to zabieg dla brwi, które rosną w różne strony, opadają albo mają prześwity. Preparat zmiękcza włos, układa go w wybranym kierunku i utrwala. Efekt jest widoczny od razu: łuk wygląda na gęstszy i wyższy, bo włoski przestają leżeć płasko i zasłaniać się nawzajem.",
   "Do laminacji zawsze dokładamy botoks. Sam zabieg laminacji jest chemiczny i wysusza włos, a botoks odbudowuje go od środka — bez tego po dwóch, trzech laminacjach brwi robią się szorstkie i łamliwe. Z tego samego powodu nie powtarzamy zabiegu częściej niż raz na miesiąc.",
   "Najczęściej łączymy laminację z koloryzacją henną pudrową i regulacją. Kolejność ma znaczenie: najpierw układamy włoski, potem widzimy realny kształt łuku i dopiero wtedy regulujemy, usuwając tylko to, co faktycznie wystaje. Regulacja przed laminacją zwykle kończy się usunięciem włosów, które po ułożeniu byłyby potrzebne.",
   "Zabieg trwa 40 minut, a z koloryzacją i regulacją godzinę. Przez pierwsze 24 godziny brwi nie moczymy i nie dotykamy, później nie wymagają niczego poza czesaniem szczoteczką rano.",
  ],
  faq=[
   ("Ile kosztuje laminacja brwi w Szczecinie?",
    "Laminacja brwi z botoksem kosztuje {cena:Laminacja brwi + botox}, a z koloryzacją i regulacją {cena:Koloryzacja brwi + laminacja + regulacja}. Laminacja rzęs z botoksem to {cena:Laminacja rzęs + botox}, z koloryzacją rzęs {cena:Koloryzacja rzęs + laminacja + botox}, a laminacja rzęs i brwi podczas jednej wizyty {cena:Laminacja rzęs + laminacja brwi}."),
   ("Jak długo trzyma się laminacja brwi?",
    "Cztery do sześciu tygodni, zależnie od tempa wzrostu włosów. Efekt schodzi stopniowo, więc nie ma momentu, w którym brwi nagle wyglądają źle."),
   ("Czy laminacja niszczy brwi?",
    "Przy zachowanych odstępach i z botoksem — nie. Problemy pojawiają się przy powtarzaniu zabiegu co dwa tygodnie i przy pomijaniu odżywienia włosa."),
   ("Laminacja czy henna pudrowa?",
    "Laminacja układa włoski, henna je barwi i wypełnia kolorem prześwity w skórze. To dwa różne efekty i najczęściej robi się je razem — dlatego mamy pozycję łączoną w cenniku."),
  ]),

 dict(
  slug="pedicure-hybrydowy-szczecin", parent="pedicure",
  h1="Pedicure hybrydowy Szczecin",
  eyebrow="Stopy · Pełne opracowanie",
  title="Pedicure hybrydowy Szczecin — od {cena:Pedicure hybrydowy (bez stopy)} | Salon BAD ANGEL",
  desc="Pedicure hybrydowy w Szczecinie {cena:Pedicure hybrydowy (bez stopy)}, z pełnym opracowaniem stopy {cena:Pedicure hybrydowy + stopy}. Osobne, zamknięte stanowisko. Salon BAD ANGEL, aleja Wyzwolenia 5/10.",
  lead="Pełne opracowanie stopy i kolor, który wytrzyma całe lato",
  match=["hybrydow", "hybryda", "Pedicure"],
  text=[
   "Pedicure hybrydowy występuje u nas w dwóch wariantach: z opracowaniem stopy i bez. Wersja bez stopy obejmuje paznokcie, wały i pokrycie hybrydą — to dobry wybór na uzupełnienie koloru między pełnymi zabiegami. Wersja pełna dokłada pięty, zrogowacenia i modzele i trwa dłużej.",
   "Pedicure robimy w zamkniętym stanowisku, osobno od części manicure. To nie jest usługa, przy której chce się siedzieć na środku salonu z nogami w misce — a dla nas oznacza spokojną pracę bez pośpiechu.",
   "Na paznokciach u stóp lakier hybrydowy trzyma się znacznie dłużej niż na dłoniach, bo płytka rośnie wolniej i nie pracuje tak intensywnie. Realnie to sześć do ośmiu tygodni, przy czym latem częściej wracamy z powodu pięt niż koloru.",
   "Wrastające paznokcie, grzybicę i głębokie pęknięcia pięt oglądamy i mówimy wprost, kiedy sprawa jest już podologiczna albo dermatologiczna. Zabieg kosmetyczny poprawi wygląd, ale nie wyleczy zmiany chorobowej i nie będziemy udawać, że jest inaczej.",
  ],
  faq=[
   ("Ile kosztuje pedicure hybrydowy w Szczecinie?",
    "Pedicure hybrydowy bez opracowania stopy to {cena:Pedicure hybrydowy (bez stopy)}, a z pełnym opracowaniem stopy {cena:Pedicure hybrydowy + stopy}. Aktualne pozycje są w cenniku na tej stronie."),
   ("Ile trwa pedicure hybrydowy?",
    "Około godziny w wersji bez stopy i około godziny i czterdziestu minut przy pełnym opracowaniu stopy."),
   ("Jak często robić pedicure hybrydowy?",
    "Latem co cztery, pięć tygodni, zimą co sześć, osiem. Kolor wytrzymuje dłużej niż stan pięt, więc to zwykle skóra decyduje o terminie."),
   ("Czy robicie pedicure dla mężczyzn?",
    "Tak, pedicure męski jest osobną pozycją. To zabieg pielęgnacyjny bez koloru: paznokcie, wały i zrogowaciały naskórek."),
  ]),
]

LANDINGS += [
 dict(
  slug="masaz-szczecin", parent="masaz",
  h1="Masaż Szczecin",
  eyebrow="Ciało · Masaż relaksacyjny",
  title="Masaż Szczecin — relaksacyjny pleców i karku {cena:Masaż relaksacyjny pleców, szyi i karku}, całego ciała | BAD ANGEL",
  desc="Masaż relaksacyjny w Szczecinie: pleców, szyi i karku {cena:Masaż relaksacyjny pleców, szyi i karku}, całego ciała {cena:Masaż relaksacyjny całego ciała}, rąk i stóp. aleja Wyzwolenia 5/10, ocena {RATING}.",
  lead="Od pół godziny na dłonie lub stopy po półtorej godziny relaksu całego ciała",
  match=["Masaż"],
  text=[
   "Najczęściej wybierana pozycja to masaż relaksacyjny pleców, szyi i karku: trzy kwadranse pracy na odcinku szyjnym, plecach i barkach. Przychodzą po niego osoby pracujące przy komputerze, kierowcy i fryzjerki — wszyscy, którzy spędzają dzień w jednej pozycji z głową pochyloną do przodu.",
   "Wszystkie masaże w cenniku są relaksacyjne — wolne, spokojne, takie, po których się odpoczywa, a nie zabiegi lecznicze. Różnią się obszarem i czasem: całe ciało to półtorej godziny, tył ciała, czyli plecy i nogi, godzina, a nogi ze stopami trzy kwadranse.",
   "Najkrótsze pozycje to masaż relaksacyjny stóp i masaż relaksacyjny rąk, po pół godziny. Dobrze sprawdzają się jako dodatek do innej wizyty albo jako krótka przerwa w środku dnia.",
   "Masaże wykonuje Oksana. Przed pierwszą wizytą pytamy o kontuzje, ciążę, żylaki, nadciśnienie i choroby przewlekłe. Przy części z nich potrzebna jest zgoda lekarza i nie robimy wyjątków.",
  ],
  faq=[
   ("Ile kosztuje masaż w Szczecinie?",
    "Masaż relaksacyjny całego ciała (1 h 30 min) {cena:Masaż relaksacyjny całego ciała}, tyłu ciała, czyli pleców i nóg (1 h) {cena:Masaż relaksacyjny pleców i nóg – tył ciała}, pleców, szyi i karku (45 min) {cena:Masaż relaksacyjny pleców, szyi i karku}, nóg i stóp (45 min) {cena:Masaż relaksacyjny nóg i stóp}. Masaż stóp i masaż rąk (po 30 min) {cena:Masaż relaksacyjny stóp} i {cena:Masaż relaksacyjny rąk}. Pełny cennik jest na tej stronie."),
   ("Który masaż wybrać na zmęczony kark?",
    "Masaż relaksacyjny pleców, szyi i karku. To masaż relaksacyjny, nie leczniczy — przy nawracającym lub przewlekłym bólu najpierw warto sprawdzić jego przyczynę u lekarza."),
   ("Czy można przyjść na masaż w ciąży?",
    "Nie w pierwszym trymestrze. Później po konsultacji, w pozycji bocznej, z pominięciem brzucha i odcinka lędźwiowego. Powiedz o ciąży przy zapisie, nie na miejscu."),
   ("Jak przygotować się do masażu?",
    "Nie jedz obficie na godzinę przed wizytą i przyjdź kilka minut wcześniej, żeby spokojnie się przebrać. Ręczniki i podkłady mamy na miejscu."),
  ]),

 dict(
  slug="mikroneedling-szczecin", parent="blizny",
  h1="Mikroneedling i redukcja blizn — Szczecin",
  eyebrow="Skóra · Konsultacja darmowa",
  title="Mikroneedling Szczecin — redukcja blizn i rozstępów | BAD ANGEL",
  desc="Mikroneedling w Szczecinie: redukcja blizn od {cena:Blizna po cesarskim cięciu}, rozstępów od {cena:Redukcja rozstępów biustu}, konsultacja darmowa. Salon BAD ANGEL, aleja Wyzwolenia 5/10, ocena {RATING}.",
  lead="Kontrolowana regeneracja skóry zamiast obietnic bez pokrycia",
  match=["blizn", "Blizna", "rozstęp", "Konsultacja", "Mikro", "Microneedling"],
  text=[
   "Mikroneedling polega na nakłuwaniu skóry cienkimi igłami na precyzyjnie ustawioną głębokość. Mikrouszkodzenia uruchamiają odbudowę kolagenu i elastyny, przez co blizna spłaszcza się i blednie, a rozstęp traci ostrą granicę i zbliża się kolorem do reszty skóry.",
   "Konsultacja jest darmowa i zawsze poprzedza pierwszy zabieg. Oglądamy zmianę, pytamy, kiedy powstała i jak się goiła, i mówimy, ilu zabiegów realnie potrzeba oraz jakiego efektu można się spodziewać. Świeże blizny reagują znacznie lepiej niż kilkunastoletnie, a bliznowce i keloidy wymagają zupełnie innego podejścia — czasem odradzamy zabieg i mówimy to wprost.",
   "Osobno pracujemy z blizną po cesarskim cięciu, ze starymi bliznami pooperacyjnymi oraz z rozstępami na biuście, brzuchu, pośladkach i udach. Blizna po cesarskim cięciu wymaga pełnego zagojenia i minimum pół roku od porodu.",
   "Seria to zwykle trzy do sześciu zabiegów w odstępach czterech, sześciu tygodni. Efektu nie widać zaraz po wyjściu z gabinetu: skóra przez dobę, dwie jest zaczerwieniona, a odbudowa kolagenu zajmuje kilka tygodni. Realny postęp ocenia się po drugim, trzecim zabiegu.",
  ],
  faq=[
   ("Ile kosztuje redukcja blizn w Szczecinie?",
    "Blizna do 5 cm to {cena:Redukcja blizn do 5 cm}, do 10 cm {cena:Redukcja blizn do 10 cm}, większe {cena:Redukcja większych blizn}. Blizna po cesarskim cięciu {cena:Blizna po cesarskim cięciu}, stare blizny pooperacyjne {cena:Stare i trudne blizny pooperacyjne}, redukcja rozstępów od {cena:Redukcja rozstępów biustu}. Konsultacja jest darmowa."),
   ("Ile zabiegów potrzeba?",
    "Zwykle trzy do sześciu, w odstępach czterech, sześciu tygodni. Dokładną liczbę podajemy po obejrzeniu blizny na darmowej konsultacji — podanie liczby wcześniej byłoby zgadywaniem."),
   ("Czy mikroneedling boli?",
    "Pracujemy w znieczuleniu miejscowym w kremie, więc odczuwalny jest ucisk i wibracja, a nie kłucie. Na cienkiej skórze i nad kośćmi bywa mniej komfortowo."),
   ("Kiedy można pracować z blizną po cesarskim cięciu?",
    "Nie wcześniej niż pół roku po porodzie i tylko przy w pełni zagojonej, niebolesnej bliźnie. Przy karmieniu piersią i powikłaniach gojenia prosimy o zgodę lekarza."),
  ]),
]
