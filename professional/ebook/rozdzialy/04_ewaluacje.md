# Rozdział czwarty. Inżynieria ewaluacji i zapewnianie jakości

Ten rozdział odpowiada na pytanie: jak zmierzyć jakość systemu z Claude tak, żeby wynikowi dało się ufać, i jak używać tego pomiaru do blokowania złych wydań. Omówimy ciągłe ewaluacje w CI, projektowanie narzędzi, które Claude wybiera trafnie, oraz kalibrację modelu w roli sędziego.

## Część pierwsza. Wykład

### Z czego składa się ewaluacja

Ewaluacja to cztery elementy: zbiór danych, uprząż uruchomieniowa, oceniający i próg.

Zbiór danych zawiera reprezentatywne, prawdziwe wejścia, przypadki brzegowe, przypadki adwersarialne, czyli celowo podchwytliwe, oraz każdą wcześniejszą porażkę z produkcji. Zbiór złożony tylko z ładnych przykładów z dokumentacji przejdzie w całości, a produkcja i tak będzie pełna błędów.

Uprząż uruchomieniowa, po angielsku harness, uruchamia dokładnie tę konfigurację, która działa w produkcji: ten sam prompt, te same narzędzia, ten sam model i te same ustawienia. Ewaluacja na innej konfiguracji mierzy coś innego niż to, co trafi do użytkowników.

Oceniający, czyli grader, może być trzech rodzajów, w kolejności preferencji. Najpierw ocena kodem: dokładne dopasowanie, wyrażenia regularne, zgodność ze schematem JSON, testy jednostkowe, asercje na wywołaniach narzędzi. Jest szybka, tania i deterministyczna. Potem model w roli sędziego z rubryką, do odpowiedzi otwartych. Na końcu człowiek. Ocena ludzka to złoty standard, ale jest wolna i droga, więc służy przede wszystkim do kalibrowania dwóch pozostałych.

Próg mówi, jaki wynik blokuje wydanie.

### Kiedy uruchamiać ewaluacje

Każda zmiana promptu systemowego, definicji lub opisów narzędzi, identyfikatora modelu, poziomu wysiłku, konfiguracji wyszukiwania albo kodu agenta uruchamia zestaw ewaluacji w CI. Nocne przebiegi na pełnym zbiorze wyłapują powolny dryf. Aktualizacja modelu uruchamia pełny zestaw przed wdrożeniem kanarkowym.

Ewaluacje układa się warstwowo. Jeśli pełny zbiór dwóch tysięcy przypadków trwa trzy godziny, programiści zaczną go pomijać. Dlatego przy każdej zmianie uruchamiasz szybki zestaw dymny, czyli smoke, liczący kilkadziesiąt do stu przypadków, plus twarde przypadki krytyczne. Pełny zbiór uruchamiasz w nocy albo przed wydaniem, najlepiej przez interfejs wsadowy, bo jest tańszy. Stabilne prefiksy buforujesz. Tańszego modelu jako sędziego używasz tylko wtedy, gdy kalibracja pokazała, że zgadza się z ludźmi.

### Bramka i szum

Wydanie blokują dwa rodzaje sygnałów. Twarda porażka przypadku krytycznego, na przykład z obszaru bezpieczeństwa, zgodności z przepisami albo poprawności schematu. I spadek łącznego wyniku większy niż zmierzony szum względem wyniku bazowego z głównej gałęzi. Wyniki zapisujesz dla każdego commita, żeby widać było trendy.

Szum to sedno wielu pytań. Wyniki modelu różnią się między przebiegami. Mierzysz więc zmienność między przebiegami, powtarzając je albo liczbą przedziały ufności metodą bootstrap, i ustawiasz progi odpowiednio. Mały zbiór nie wykryje małej różnicy. Przykład: nowy prompt daje osiemdziesiąt trzy procent zamiast osiemdziesięciu jeden na zbiorze pięćdziesięciu przypadków. Dwa punkty procentowe na pięćdziesięciu przypadkach to jeden przypadek, czyli prawie na pewno szum. Przed decyzją potrzebujesz powtórzeń, przedziałów ufności, większego zbioru i progu większego niż zmierzony szum. Ustawienie temperatury na zero zmniejsza zmienność, ale jej nie usuwa, a zbiór dalej jest za mały. Z drugiej strony bramka blokująca przy każdym spadku o dziesiątą część punktu będzie co chwilę blokować wydania przez szum.

### Zanieczyszczenie zbioru

Przypadków ewaluacyjnych nie wstawiasz do promptu jako przykładów few shot, czyli przykładów w prompcie. Jeśli ten sam przykład jest w prompcie i w zbiorze testowym, wynik jest zawyżony. Trzymasz część zbioru odłożoną, czyli held out, i odświeżasz zbiór nowymi próbkami z produkcji.

Nowy segment, na przykład nowy produkt, którego asystent jeszcze słabo obsługuje, dostaje własny zestaw z własnym wynikiem. Jeśli wmieszasz go do ugruntowanego zestawu regresyjnego, główny wynik spadnie z powodów niezwiązanych z żadną regresją, a roczny trend przestanie być porównywalny.

### Ewaluacje agentów

Agenta oceniasz po wyniku końcowym i po ograniczeniach procesu, a nie po dokładnej trajektorii. Wynik końcowy to na przykład: testy przechodzą, zgłoszenie zostało poprawnie zaktualizowane. Ograniczenia procesu to: brak zakazanych wywołań narzędzi, liczba kroków i koszt w limicie. Do tego samego wyniku prowadzi wiele poprawnych ścieżek. Test wymagający identycznej sekwencji wywołań jest kruchy i karze poprawne rozwiązania.

### Narzędzia, które Claude wybiera trafnie

Wybór narzędzia też da się ocenić. Budujesz zestaw promptów z oczekiwanym narzędziem albo z oczekiwaniem, że żadne narzędzie nie zostanie użyte. Mierzysz trafność wyboru i poprawność argumentów. Uruchamiasz ten zestaw przy każdej zmianie nazw lub opisów narzędzi i przy zmianie modelu. Testy kontraktu serwera, sprawdzające schemat wejścia i format odpowiedzi, nie wykryją, że nowe narzędzie o podobnym opisie zaczęło przechwytywać wywołania.

Nazwy narzędzi mają być jasne i rozróżnialne, najlepiej z przestrzenią nazw według usługi. Na przykład wyszukiwanie zgłoszeń w systemie zadań i wyszukiwanie zgłoszeń w repozytorium kodu mają różne przedrostki. Opisy mówią, co narzędzie robi, kiedy go używać, a kiedy nie, co znaczy każdy parametr, jakie są formaty i przykłady oraz jakie są ograniczenia. Opis narzędzia jest promptem i najważniejszym czynnikiem wyboru. Dwa narzędzia nazwane search i find, z prawie tym samym opisem, to proszenie się o kłopoty.

Mniej, ale lepszych narzędzi. Nakładające się narzędzia łączysz w jedno dobrze zaprojektowane. Jeśli przepływ zawsze łączy listę użytkowników, listę wydarzeń i utworzenie wydarzenia, lepsze jest jedno narzędzie do planowania spotkania.

Schemat jest precyzyjny: typy, wyliczenia, pola wymagane, wzorce. Tryb strict gwarantuje poprawne wejścia. Nazwy parametrów są znaczące, na przykład identyfikator użytkownika, a nie samo id.

Odpowiedzi narzędzi projektujesz dla modelu. Zwracasz treściwe informacje, na przykład nazwy, a nie same nieprzejrzyste identyfikatory. Duże wyniki paginujesz i przycinasz ze wskazówką, na przykład pokazano dwadzieścia z trzystu czterdziestu, zawęź filtrem. Błędy zwracasz z instrukcją naprawy, na przykład nie znaleziono klienta, spróbuj pełnego adresu e-mail.

Ulepszasz narzędzia na podstawie dowodów. Czytasz zapisy porażek: złe narzędzie, złe argumenty, zbędne wywołania. Poprawiasz opisy i ponownie uruchamiasz ewaluację wyboru. Sam Claude może pomóc analizować zapisy i proponować lepsze opisy. Dopisanie do promptu, żeby model uważał przy wyborze narzędzia, nie usuwa niejednoznaczności. Większy model też nie, a kosztuje więcej.

### Kalibracja modelu w roli sędziego

Sędzia potrzebuje rubryki. Rubryka zawiera konkretne, obserwowalne kryteria: wymagane fakty, zakazane twierdzenia, format, ton. Ma zdefiniowaną skalę z kotwicami, czyli opisem, co dokładnie oznacza każda ocena. Na przykład ocena dwa oznacza jedną błędną informację faktograficzną. Najlepiej, gdy jest też odpowiedź wzorcowa. Sędzia najpierw uzasadnia, a dopiero potem ocenia. Skale dwustopniowe albo krótkie skale porządkowe są bardziej wiarygodne niż skala od jednego do dziesięciu bez opisu, którą każdy, także model, rozumie inaczej. Jedno kryterium na jedno wywołanie sędziego zmniejsza zamieszanie. Przy raportach z wieloma wymaganymi sekcjami lepiej sprawdzać każdą sekcję osobno niż wystawiać jedną całościową ocenę, która może ukryć brak całej sekcji.

Kalibracja wygląda tak. Ludzie oznaczają próbkę, najlepiej co najmniej dwie osoby, i mierzysz zgodność między nimi. Potem porównujesz sędziego z ludźmi: odsetek zgodności, współczynnik kappa Cohena, macierz pomyłek. Poprawiasz rubrykę, aż zgodność będzie akceptowalna. Następnie sprawdzasz okresowo i zawsze po zmianie modelu sędziego, rubryki albo formatu ocenianych odpowiedzi.

Sędziowie mają znane skrzywienia. Skrzywienie pozycji: w porównaniu parami sędzia woli pierwszą odpowiedź, więc zamieniasz kolejność i uśredniasz. Skrzywienie długości: dłuższe odpowiedzi wyglądają lepiej. Preferencja własnych odpowiedzi: sędzia faworyzuje teksty wygenerowane przez ten sam model, więc używasz innego albo mocniejszego modelu i weryfikujesz z ludźmi. I pobłażliwość. Wyższa temperatura sędziego, dla różnorodności, tylko zwiększa szum.

Porównanie parami, czyli wersja A kontra wersja B z zamianą kolejności, jest czulsze na różnice i dobre do wyboru między wersjami. Ocena punktowa z rubryką nadaje się do bezwzględnej bramki, na przykład jakość co najmniej cztery na pięć.

Sędzia jest wersjonowanym artefaktem. Wersjonujesz prompt sędziego, model i rubrykę. Zmiana sędziego to zmiana przyrządu pomiarowego, którą trzeba zwalidować, zanim jego wyniki zaczną blokować wydania. Nigdy nie zmieniasz sędziego i promptu produktu jednocześnie, bo wtedy nie wiesz, co spowodowało zmianę wyniku.

## Część druga. Pułapki

Pierwsza pułapka: model sam ocenia, czy jego odpowiedź jest dobra, bez kalibracji.

Druga pułapka: skala od jednego do dziesięciu bez kotwic.

Trzecia pułapka: wnioski z dwóch punktów różnicy na pięćdziesięciu przypadkach.

Czwarta pułapka: temperatura zero jako sposób na usunięcie szumu.

Piąta pułapka: ten sam przykład w prompcie i w zbiorze testowym.

Szósta pułapka: wymaganie od agenta identycznej sekwencji wywołań.

Siódma pułapka: dwa narzędzia o prawie tym samym opisie i prośba w prompcie, żeby model uważał.

Ósma pułapka: zmiana sędziego i promptu produktu w tym samym czasie. Albo sędzia na aliasie modelu, który po cichu zmienił wersję.

Dziewiąta pułapka: pełny zbiór przy każdym commicie, przez co ludzie obchodzą ewaluacje.

Dziesiąta pułapka: zbiór złożony tylko z ładnych przykładów.

Jak rozpoznać typ pytania. Za wolne i pomijają kieruje do warstw: zestaw dymny przy zmianie, pełny w nocy. Fałszywe alarmy kierują do progu opartego na szumie. Sędzia niezgodny z ekspertami kieruje do rubryki, kotwic i kalibracji z ludźmi. Mała różnica, mały zbiór, wahające się wyniki kierują do powtórzeń, przedziałów ufności i większego zbioru. Wybiera złe narzędzie i podobne narzędzia kierują do nazw, opisów, łączenia narzędzi i ewaluacji wyboru. Wynik nagle wzrósł, choć produkt się nie zmienił, kieruje do zmiany przyrządu pomiarowego, czyli sędziego.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Poprawa, której nie było

Bank co tydzień ocenia asystenta doradztwa hipotecznego sędzią LLM. Przez osiem miesięcy sędzia używał jednej wersji modelu, a wyniki utrzymywały się w okolicy cztery i jedna dziesiąta na pięć. W zeszłym tygodniu wywołanie sędziego przełączono na alias, który wskazał nowszą wersję modelu, i wynik skoczył do czterech i pół. Asystent, jego prompty i wyszukiwanie się nie zmieniły. Kierownictwo chce zgłosić poprawę zarządowi.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsze działanie: ocenić nowym sędzią zestaw kalibracyjny oznaczony przez ludzi i zaakceptować go tylko wtedy, gdy jego zgodność z ludźmi dorównuje staremu sędziemu. Drugie działanie: przypiąć sędziego do konkretnej wersji modelu, a każdą późniejszą zmianę sędziego traktować jako osobne zdarzenie rekalibracji. Lekcja: jeśli produkt się nie zmienił, a wynik tak, to zmienił się przyrząd pomiarowy.

### Scenariusz drugi. Wysoki wynik offline, rosnące skargi

Asystent rozliczeń w firmie energetycznej przechodzi dziewięćdziesiąt siedem procent zestawu offline, a skargi na złe wyjaśnienia rachunków wzrosły w tym kwartale o czterdzieści procent. Tylko około jednego procenta rozmów dostaje ocenę, prawie wyłącznie od niezadowolonych klientów. Specjaliści mogą poświęcić cztery godziny tygodniowo na pracę nad jakością.

Dwie poprawne miary. Cotygodniowa losowa próbka rozmów produkcyjnych, oceniana przez specjalistów według spisanej rubryki. Daje nieobciążony, precyzyjny obraz. I odsetki sygnałów pośrednich we wszystkich rozmowach, takich jak przeformułowane pytania i eskalacje do konsultanta. Obejmują każdą rozmowę i pokazują trendy. Zestaw offline przestał reprezentować produkcję, a dobrowolne oceny są rzadkie i zawyżone przez niezadowolonych.

### Scenariusz trzeci. Nowy format, stary sędzia

Narzędzie kancelarii prawnej do streszczania umów jest oceniane przez sędziego skalibrowanego na dwustu streszczeniach oznaczonych przez prawników, z dziewięćdziesięcioma jeden procentami zgodności. W zeszłym miesiącu narzędzie przeszło ze streszczeń prozą na wypunktowaną tabelę ryzyk. Od tego czasu sędzia zalicza dziewięćdziesiąt pięć procent wyników, ale prawnicy w wyrywkowej kontroli czterdziestu streszczeń odrzucili jedenaście, głównie przez ryzyka przypisane do złego poziomu istotności.

Poprawna odpowiedź: ponowna kalibracja na etykietach prawników dla streszczeń w nowym formacie, z dodanym kryterium poziomu istotności i z nadreprezentacją błędów tego typu. Sędzia był kalibrowany na innym formacie i jego rubryka nigdy nie obejmowała tego rodzaju błędu.

### Scenariusz czwarty. Nowy produkt w starym zestawie

Asystent wsparcia firmy programistycznej ma zestaw regresyjny trzystu przypadków z rocznym trendem. Firma uruchamia wsparcie dla nowego produktu, z którym asystent radzi sobie słabo. Zespół produktu chce od razu dodać sto pięćdziesiąt przypadków o nowym produkcie do istniejącego zestawu.

Poprawna odpowiedź: osobny zestaw dla nowego produktu z własnym wynikiem, a istniejący zestaw bez zmian. Przypadki, które osiągną stabilny poziom, mogą później przejść do zestawu regresyjnego. Wmieszanie słabego segmentu zniszczyłoby porównywalność trendu i ukryło prawdziwe regresje.

## Część czwarta. Powtórka

Ewaluacja to zbiór danych, uprząż uruchamiająca konfigurację produkcyjną, oceniający i próg. Oceniający w kolejności: kod, sędzia z rubryką, człowiek do kalibracji.

Ewaluacje uruchamia każda zmiana promptu, narzędzi, modelu, wysiłku, wyszukiwania i kodu agenta. Szybki zestaw dymny przy zmianie, pełny w nocy i przed wydaniem.

Wydanie blokuje porażka przypadku krytycznego albo spadek większy niż zmierzony szum. Mała różnica na małym zbiorze to szum.

Zbiór jest reprezentatywny, z przypadkami brzegowymi, adwersarialnymi i porażkami z produkcji. Nie mieszasz przykładów z promptu ze zbiorem testowym. Nowy segment dostaje osobny zestaw.

Agenta oceniasz po wyniku i ograniczeniach, a nie po dokładnej trajektorii.

Narzędzia mają jasne nazwy z przestrzenią nazw, opisy mówiące kiedy tak, a kiedy nie, precyzyjne schematy, tryb strict i błędy z instrukcją naprawy. Wybór narzędzi też się ewaluuje.

Sędzia ma rubrykę z kotwicami, uzasadnia przed oceną, jest kalibrowany na etykietach ludzi i przypięty do wersji. Zmiana sędziego to zmiana przyrządu pomiarowego.
