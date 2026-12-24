# Rozdział czwarty. Ewaluacje, czyli jak mierzyć jakość

Zmieniasz prompt i wydaje ci się, że odpowiedzi są lepsze. Tylko czy naprawdę są? W tym rozdziale nauczysz się budować pomiar, któremu można ufać, i używać go do zatrzymywania złych wydań. Taki pomiar to ewaluacja.

## Z czego składa się ewaluacja

Ewaluacja ma cztery części.

Pierwsza część to zbiór przypadków, czyli wejść, na których sprawdzasz system. Druga część to program, który te przypadki uruchamia. Po angielsku nazywa się harness. Musi używać dokładnie tej samej konfiguracji co produkcja: tego samego promptu, modelu i narzędzi. W przeciwnym razie mierzysz system, którego nikt nie używa.

Trzecia część to oceniający, po angielsku grader. Najlepszym oceniającym jest zwykły kod. Sprawdzi, czy odpowiedź zgadza się ze schematem, czy zawiera właściwą kwotę i czy agent wywołał odpowiednie narzędzie. Jest szybki, tani i zawsze ocenia tak samo. Do odpowiedzi otwartych, na przykład do streszczeń, potrzebujesz drugiego modelu w roli sędziego. Człowiek ocenia najlepiej, ale najwolniej i najdrożej. Dlatego jego ocen używasz głównie do sprawdzania, czy sędzia się nie myli.

Czwarta część to próg, czyli wynik, poniżej którego zmiana nie przechodzi.

## Skąd brać przypadki

Zatrzymajmy się przy pierwszej części, czyli przy zbiorze przypadków. Ma on wyglądać jak prawdziwy ruch. Potrzebne są w nim zwykłe pytania użytkowników, przypadki nietypowe i takie, które celowo próbują zmylić model. Do tego dokładasz każdą ważną porażkę z produkcji. Zbiór złożony z ładnych przykładów z dokumentacji przejdzie w całości i niczego cię nie nauczy.

Przy zbieraniu przypadków uważaj na jeden błąd. W prompcie często umieszcza się przykłady dobrych odpowiedzi, po angielsku few shot. Jeśli ten sam przykład jest w prompcie i w zbiorze testowym, model dostaje pytanie razem z odpowiedzią i wynik jest zawyżony. Dlatego część zbioru odkładasz i nigdy nie używasz jej przy pisaniu promptu. Taka odłożona część nazywa się po angielsku held out.

### Przypadek. Wysoki wynik i rosnące skargi

Asystent firmy energetycznej tłumaczy klientom rachunki. Przechodzi dziewięćdziesiąt siedem procent testów, a mimo to skargi na błędne wyjaśnienia wzrosły w tym kwartale o czterdzieści procent. Kciukiem w górę albo w dół ocenia rozmowę tylko jeden procent klientów, prawie zawsze niezadowolonych. Specjaliści od rozliczeń mogą poświęcić cztery godziny w tygodniu. Jakie dwa pomiary pokażą prawdziwą jakość?

### Rozwiązanie

Pierwszy to losowa próbka rozmów, którą specjaliści co tydzień oceniają według spisanych kryteriów. Próbka jest mała, ale uczciwa, bo losowa. Drugi obejmuje wszystkie rozmowy i liczy sygnały pośrednie, takie jak zadanie tego samego pytania innymi słowami albo prośba o konsultanta. Stary zbiór testów po prostu przestał przypominać to, o co klienci pytają dzisiaj.

### Przypadek. Nowy produkt w starym zestawie

Firma programistyczna ma zestaw trzystu testów i od roku śledzi jego wynik. Teraz uruchamia nowy produkt, z którym asystent radzi sobie jeszcze słabo. Zespół chce od razu dołożyć do zestawu sto pięćdziesiąt pytań o ten produkt. Czy to dobry pomysł?

### Rozwiązanie

Nie, bo wynik natychmiast spadnie, chociaż nic się nie zepsuło, a porównanie z całym rokiem straci sens. Nowy produkt powinien dostać osobny zestaw z osobnym wynikiem. Gdy asystent się go nauczy, sprawdzone pytania można przenieść do głównego zestawu.

## Kiedy uruchamiać testy

Masz już dobry zbiór przypadków. Pora ustalić, kiedy go używać. Ewaluację uruchamia każda zmiana, która może wpłynąć na odpowiedzi. Należą do nich prompt, opisy narzędzi, model, poziom wysiłku i sposób wyszukiwania dokumentów. Uruchamia się sama, w potoku CI, czyli w systemie, który automatycznie sprawdza każdą zmianę w repozytorium.

Pojawia się jednak kłopot z czasem. Jeśli pełny zestaw ma dwa tysiące przypadków i trwa trzy godziny, programiści zaczną go omijać. Dlatego dzielisz testy na dwie warstwy. Przy każdej zmianie działa szybki zestaw, liczący najwyżej sto przypadków. Nazywa się zestawem dymnym, po angielsku smoke. Zawsze są w nim przypadki krytyczne, na przykład dotyczące bezpieczeństwa. Pełny zestaw uruchamiasz w nocy i przed wydaniem, najlepiej w tańszym przetwarzaniu wsadowym.

## Kiedy wynik zatrzymuje wydanie

Testy uruchomiły się i pokazały wynik. Teraz trzeba zdecydować, czy przepuścić zmianę. Wydanie blokują dwie rzeczy. Pierwsza to błąd w przypadku krytycznym, bo tam wystarczy jeden. Druga to wyraźny spadek całego wyniku. Pozostaje pytanie, co znaczy „wyraźny”.

Model nie odpowiada za każdym razem identycznie, więc wynik trochę się waha, nawet gdy nic nie zmieniasz. To wahanie nazywamy szumem. Mierzysz je, uruchamiając ten sam test kilka razy. Wydanie blokuje dopiero spadek większy niż szum. Jeśli bramka reaguje na każdą dziesiątą część punktu, zatrzyma nawet zmianę, która dotyczy samych komentarzy w kodzie.

Pamiętaj też o wielkości zbioru. Załóżmy, że stary prompt miał osiemdziesiąt dwa procent, a nowy ma osiemdziesiąt cztery, ale na pięćdziesięciu przypadkach. Różnica to jeden przypadek, czyli praktycznie nic. Zanim ogłosisz sukces, powtórz test i powiększ zbiór. Zła odpowiedź proponuje zwykle ustawienie temperatury na zero. Nowsze modele nie mają już tego ustawienia, a tam, gdzie jeszcze działa, zmniejsza wahania, ale ich nie usuwa.

## Model w roli sędziego

Dotąd zakładaliśmy, że samej ocenie można ufać. Gdy odpowiedzi ocenia drugi model, trzeba to dopiero sprawdzić. Taki sędzia potrzebuje jasnych kryteriów, po angielsku rubric. Prośba o ocenę od jednego do dziesięciu nie wystarczy, bo nikt nie wie, czym różni się szóstka od siódemki. Lepiej działa krótka skala, w której każda ocena ma opis. Na przykład dwójka oznacza, że w odpowiedzi jest jeden błędny fakt. Każ sędziemu najpierw napisać uzasadnienie, a dopiero potem wystawić ocenę. Jeśli raport ma pięć obowiązkowych części, oceniaj każdą osobno, bo jedna ogólna ocena może ukryć brak całej części.

Zanim sędziemu zaufasz, porównujesz go z ludźmi. To właśnie kalibracja. Dwie osoby oceniają tę samą próbkę, a ty sprawdzasz najpierw, czy zgadzają się ze sobą. Potem sprawdzasz, czy sędzia zgadza się z nimi. Jeśli nie, poprawiasz kryteria i próbujesz jeszcze raz. Na egzaminie możesz spotkać nazwę kappa Cohena. To miara zgodności, która odejmuje zgodność przypadkową.

Nawet sprawdzony sędzia ma swoje słabości. Gdy porównuje dwie odpowiedzi, chętniej wybiera pierwszą, więc zamieniasz je miejscami i pytasz drugi raz. Lubi odpowiedzi długie. Lubi też teksty napisane przez taki sam model jak on, dlatego na sędziego lepiej wybrać inny.

Pozostaje wybór sposobu oceniania. Porównanie dwóch wersji obok siebie najlepiej pokazuje, która jest lepsza. Ocena punktowa pasuje do bramki, bo mówi, czy wersja jest wystarczająco dobra.

### Przypadek. Nowy format i stary sędzia

Kancelaria używa narzędzia do streszczania umów. Sędzia był sprawdzony na dwustu streszczeniach ocenionych przez prawników i zgadzał się z nimi w dziewięćdziesięciu jeden procentach. Miesiąc temu narzędzie przestało pisać zwykłe streszczenia, a zaczęło tworzyć tabelę ryzyk. Sędzia zalicza teraz prawie wszystko. Prawnicy sprawdzili jednak czterdzieści tabel i odrzucili jedenaście, głównie za ryzyka wpisane na złym poziomie ważności. Jak odzyskać zaufanie do sędziego?

### Rozwiązanie

Trzeba skalibrować go od nowa, na tabelach ocenionych przez prawników. Do kryteriów dochodzi poziom ważności, a w próbce powinno być szczególnie dużo takich pomyłek. Sędzia uczył się na innym formacie i nikt mu nie powiedział, że ma pilnować ważności.

### Przypadek. Poprawa, której nie było

Bank co tydzień ocenia asystenta kredytowego. Robi to model w roli sędziego. Przez osiem miesięcy ocena wynosiła około cztery i jedna dziesiąta na pięć możliwych punktów. W zeszłym tygodniu sędziego przełączono na nazwę zastępczą, która wskazała nowszy model, i ocena skoczyła do czterech i pół. Sam asystent się nie zmienił, ale kierownictwo chce pochwalić się poprawą przed zarządem. Jakie dwa kroki podjąć?

### Rozwiązanie

Skoro asystent jest taki sam, zmieniła się miarka. Po pierwsze, nowy sędzia ocenia próbkę opisaną wcześniej przez ludzi. Przyjmujesz go tylko wtedy, gdy zgadza się z nimi tak samo dobrze jak stary. Po drugie, przypinasz sędziego do konkretnej wersji modelu, a każdą jego zmianę traktujesz jak ponowną kalibrację. Z tego samego powodu nigdy nie zmieniasz jednocześnie sędziego i ocenianego promptu, bo nie wiadomo, co wtedy poruszyło wynik.

## Jak oceniać agenta

Na razie ocenialiśmy pojedyncze odpowiedzi. Agent wykonuje wiele kroków i ten sam cel może osiągnąć różnymi drogami. Test, który wymaga identycznej kolejności wszystkich kroków, będzie więc karał poprawne rozwiązania.

Dlatego oceniasz dwie rzeczy: wynik i granice. Wynik to na przykład przechodzące testy albo poprawnie zmienione zgłoszenie. Granice to rzeczy, których agentowi nie wolno: użyć zakazanego narzędzia, przekroczyć liczby kroków albo budżetu. Kolejność sprawdzasz tylko tam, gdzie wynika z reguły, na przykład gdy kopia zapasowa musi powstać przed usunięciem danych.

## Narzędzia, które Claude wybiera trafnie

Jednemu krokowi agenta warto przyjrzeć się osobno. Jest nim wybór narzędzia, który też można mierzyć. Przygotowujesz pytania i zapisujesz, które narzędzie powinno zostać użyte, a przy części z nich, że żadne. Test uruchamiasz po każdej zmianie nazw i opisów. Zwykłe testy techniczne nie zauważą, że nowe narzędzie z podobnym opisem zaczęło podkradać wywołania staremu.

Gdy Claude wybiera źle, winny jest najczęściej opis. Dobry opis mówi, co narzędzie robi, kiedy go używać i kiedy go nie używać. Nazwy też mają pomagać. Jeśli masz wyszukiwanie zgłoszeń w dwóch systemach, dodaj do każdej nazwy przedrostek z nazwą systemu. Dopisanie do promptu, żeby model uważał przy wyborze, nie usuwa niejasności, a mocniejszy model tylko podnosi koszt.

Lepiej mieć mniej narzędzi, ale dobrze przemyślanych. Jeśli umówienie spotkania wymaga zawsze trzech wywołań po kolei, zrób z nich jedno narzędzie.

Zadbaj także o to, co narzędzie odsyła. Model potrzebuje nazw i treści, a nie samych numerów. Długą listę skracasz i dodajesz wskazówkę: pokazano dwadzieścia z trzystu czterdziestu wyników, użyj filtra. Podobnie błąd powinien mówić, co zrobić dalej: nie znaleziono klienta, spróbuj podać pełny adres e-mail.

## Na koniec rozdziału

Pomiar jest wart tyle, ile zaufanie do niego. Gdy zobaczysz wynik, najpierw zapytaj, czy różnica jest większa niż szum. Potem zapytaj, czy przypadki przypominają prawdziwy ruch i czy sam oceniający się nie zmienił. W następnym rozdziale zajmiemy się sytuacją, w której błąd agenta może wyrządzić prawdziwą szkodę.
