# Rozdział dziesiąty. Podstawy inżynierii oprogramowania

Ten rozdział odpowiada na pytanie: jaką ogólną wiedzę programistyczną zakłada egzamin? Podstawy inżynierii oprogramowania to ponad siedem procent punktów, a w modułach kursu jest o nich niewiele. Jeśli programujesz na co dzień, potraktuj ten rozdział jako szybkie przypomnienie, od razu powiązane z Claude.

## Część pierwsza. Wykład

### REST i HTTP

REST API udostępnia zasoby pod adresami i używa metod HTTP. Get odczytuje. Post tworzy albo uruchamia operację. Put zastępuje całość. Patch zmienia część. Delete usuwa.

Ważne jest pojęcie idempotencji. Get, put i delete można powtórzyć bez dodatkowego skutku. Post zwykle nie, więc ponowienie może utworzyć drugi obiekt. Stąd klucz idempotencji przy płatnościach.

Kody odpowiedzi czytasz po pierwszej cyfrze. Dwieście i dalej oznacza sukces. Czterysta i dalej to błąd po stronie klienta, czyli zwykle trzeba poprawić żądanie. Pięćset i dalej to błąd serwera, czyli można spróbować ponownie. Wyjątkiem w grupie czterysta jest czterysta dwadzieścia dziewięć, który ponawiasz po odczekaniu.

Żądanie do Claude to właśnie post z treścią w formacie JSON, z nagłówkami uwierzytelnienia i wersji. Klucz jest w nagłówku, nigdy w adresie, bo adresy trafiają do logów.

### JSON i schematy

JSON to tekstowy format danych: obiekty, listy, teksty, liczby, wartości logiczne i null. JSON Schema opisuje, jak dane mają wyglądać: jakie pola, jakich typów, które wymagane. Claude używa schematów w dwóch miejscach: w wejściu narzędzi i w odpowiedziach o ustalonej strukturze.

JSON czytasz parserem, nie wyrażeniem regularnym. Po sparsowaniu sprawdzasz zgodność ze schematem, a potem reguły biznesowe. To trzy różne poziomy: poprawna składnia, poprawny kształt, poprawna treść.

Dobre API jest wyrozumiałe dla rozszerzeń. Nowe pole w odpowiedzi nie powinno psuć twojego kodu.

### Programowanie asynchroniczne

Wywołanie modelu trwa sekundy, a przez większość tego czasu program tylko czeka na sieć. Programowanie asynchroniczne pozwala w tym czasie robić coś innego. W Pythonie służą do tego słowa async i await oraz asynchroniczna wersja klienta.

Zysk pojawia się, gdy masz wiele niezależnych wywołań. Dziesięć zapytań po trzy sekundy, wykonanych po kolei, to pół minuty. Wykonane równolegle to niewiele ponad trzy sekundy. Pojedyncze wywołanie nie przyspieszy.

Równoległość trzeba ograniczać. Semafor pozwala najwyżej na określoną liczbę wywołań naraz. Bez niego tysiąc jednoczesnych żądań skończy się błędami limitu. Drugi częsty błąd to blokujące wywołanie w kodzie asynchronicznym, które zatrzymuje całą aplikację.

### Zdarzenia, websockety i webhooki

Są trzy sposoby na dane, które przychodzą z czasem. Zdarzenia wysyłane przez serwer, po angielsku server sent events, płyną w jedną stronę, od serwera do klienta, zwykłym połączeniem HTTP. Tak działa strumieniowanie w Messages API. Websocket to stałe połączenie w obie strony, przydatne na przykład w rozmowie głosowej albo wspólnej edycji. Webhook odwraca kierunek: to serwer wywołuje twój adres, gdy coś się stanie, więc nie musisz ciągle pytać o status.

### Kontrola wersji

Git zapisuje historię zmian. Pracujesz na gałęzi, robisz małe commity z jasnym opisem, a przez pull request prosisz o przegląd. Mały pull request ktoś naprawdę przeczyta. Ogromny zostanie zatwierdzony na oko.

W projekcie z Claude w repozytorium są nie tylko pliki kodu, ale też prompty, definicje narzędzi, zestawy ewaluacji i wspólna konfiguracja. Sekretów tam nie ma. Jeśli sekret trafił do repozytorium, zostaje w historii nawet po usunięciu z pliku. Najpierw unieważniasz klucz, a potem czyścisz historię.

Polecenia, które przepisują wspólną historię, takie jak wymuszone wypchnięcie, są groźne. Wycofanie zmiany nowym commitem jest bezpieczniejsze.

### Przegląd kodu

Code review ma znaleźć błędy, sprawdzić bezpieczeństwo i podzielić się wiedzą. Styl i formatowanie sprawdza automat, żeby ludzie mogli skupić się na logice.

Kod napisany przez Claude przechodzi taki sam przegląd jak każdy inny. Odpowiada za niego osoba, która go scala. Dobrym uzupełnieniem jest wstępny przegląd przez osobnego subagenta ze świeżym kontekstem, bo nie jest przywiązany do przyjętego wcześniej rozwiązania. Nie zastępuje on jednak człowieka przy ważnych zmianach.

### Testy

Testy tworzą piramidę. Na dole jest dużo testów jednostkowych, szybkich i dotyczących małych fragmentów. Wyżej testy integracyjne, które sprawdzają współpracę części. Na górze niewiele testów całej ścieżki użytkownika.

Wywołanie modelu w teście jednostkowym zastępujesz atrapą, żeby test był szybki, darmowy i powtarzalny. Jakość odpowiedzi modelu mierzysz ewaluacją.

W podejściu test driven development najpierw piszesz test, potem kod. Dobrze pasuje to do pracy z Claude, bo test jest jednoznacznym celem. Trzeba tylko pilnować, żeby agent nie dopasował testu do błędnego kodu.

### Refaktoryzacja

Refaktoryzacja zmienia budowę kodu, a nie jego zachowanie. Warunkiem są testy, które to potwierdzą. Małą robisz przy okazji: lepsza nazwa, wydzielona funkcja. Dużą dzielisz na etapy, które można osobno sprawdzić i wycofać.

Gdy testów brakuje, najpierw piszesz testy charakteryzujące, czyli takie, które zapisują obecne zachowanie, nawet dziwne. Refaktoryzacji nie mieszasz z nową funkcją w jednym pull requeście, bo nie wiadomo wtedy, skąd wziął się błąd.

### Ciągła integracja i wdrażanie

Ciągła integracja, w skrócie CI, przy każdej zmianie buduje projekt, uruchamia testy i lintery. Ciągłe dostarczanie, w skrócie CD, przygotowuje sprawdzoną wersję do wdrożenia, a czasem wdraża ją automatycznie.

W projekcie z modelem dodajesz do tego procesu ewaluację. Zmiana promptu, która obniża wynik poniżej progu, nie przechodzi, tak samo jak zmiana psująca testy.

### Projektowanie aplikacji

Kilka zasad pomaga utrzymać aplikację z Claude w dobrym stanie. Kod, który rozmawia z modelem, trzymasz w jednej warstwie. Dzięki temu zmiana modelu albo platformy dotyczy jednego miejsca. Prompty trzymasz poza logiką. Klienta API tworzysz raz i używasz wielokrotnie, zamiast budować go przy każdym żądaniu. Ustawienia pobierasz z konfiguracji.

Dla wolnych zadań używasz kolejki. Użytkownik od razu dostaje potwierdzenie, a praca dzieje się w tle. Kolejka wygładza też ruch, więc rzadziej trafiasz na limity.

### Interfejsy Claude

Egzamin zakłada też orientację w produktach. Aplikacja Claude w przeglądarce i na komputerze służy ludziom do pracy i rozmowy. Claude Code działa na plikach projektu i korzysta z jego ustawień. API i SDK służą do budowania własnych aplikacji.

Z tego wynika częsta niespodzianka. Prompt działa w aplikacji Claude, a przez API daje inny wynik. Przez API model dostaje tylko to, co wyślesz. Nie ma instrukcji, pamięci ani narzędzi, które dodaje gotowy produkt. Podobnie Claude Code czyta plik CLAUDE, a zwykłe żądanie do API o nim nie wie.

## Część druga. Pułapki

Pierwsza pułapka: ponawianie żądania post ze skutkiem ubocznym bez klucza idempotencji.

Druga pułapka: tysiąc równoległych wywołań bez ograniczenia.

Trzecia pułapka: programowanie asynchroniczne jako sposób na szybszą pojedynczą odpowiedź.

Czwarta pułapka: testy jednostkowe, które łączą się z prawdziwym modelem i czasem zawodzą.

Piąta pułapka: duża refaktoryzacja bez testów.

Szósta pułapka: scalenie kodu bez czytania, bo napisał go dobry model i testy przeszły.

Siódma pułapka: założenie, że API zna ustawienia z aplikacji Claude albo z Claude Code.

## Część trzecia. Scenariusze

Te scenariusze nie pochodzą z banku pytań. Powstały po to, żeby przećwiczyć materiał, którego w banku jest mało.

### Scenariusz pierwszy. Dwieście recenzji po kolei

Skrypt analizuje na żywo dwieście recenzji, jedną po drugiej, po trzy sekundy każda. Trwa to dziesięć minut, a menedżer czeka na wynik przed ekranem. Po uruchomieniu wszystkich naraz pojawiły się błędy czterysta dwadzieścia dziewięć.

Dobre rozwiązanie to klient asynchroniczny z semaforem, na przykład dziesięć wywołań naraz, i ponowienia z odstępem. Czas spada do około minuty. Gdyby nikt nie czekał, lepsze byłoby przetwarzanie wsadowe.

### Scenariusz drugi. Prompt zmieniony w piątek

Ktoś poprawił prompt bezpośrednio na serwerze produkcyjnym. W poniedziałek jakość jest gorsza, a nikt nie wie, co się zmieniło i jak wrócić.

Prompt powinien być w repozytorium, przechodzić przegląd i ewaluację, a wdrażać się jak kod. Wtedy różnica jest widoczna, a powrót zajmuje chwilę.

### Scenariusz trzeci. Wielki pull request od agenta

Agent przygotował jedną zmianę obejmującą sto dwadzieścia plików. Zawiera refaktoryzację, nową funkcję i aktualizację bibliotek. Testy przechodzą.

Najlepszy krok to podział na mniejsze zmiany: osobno biblioteki, osobno refaktoryzacja, osobno funkcja. Każdą da się przejrzeć i wycofać. Zielone testy sprawdzają tylko to, co ktoś przewidział.

### Scenariusz czwarty. Działa w aplikacji, nie działa w kodzie

Zespół przygotował prompt w aplikacji Claude, w projekcie z instrukcjami i dołączonymi dokumentami. Po przeniesieniu samego promptu do kodu odpowiedzi są ogólne i bez danych firmy.

Żądanie do API nie zawiera instrukcji ani dokumentów z projektu. Trzeba je przekazać jawnie: zasady w prompcie systemowym, a dokumenty w wiadomości albo przez wyszukiwanie.

## Część czwarta. Powtórka

Get, put i delete można powtórzyć bezpiecznie, post zwykle nie.

Czterysta to błąd żądania, pięćset to błąd serwera, a czterysta dwadzieścia dziewięć każe poczekać.

JSON: najpierw składnia, potem kształt, potem treść.

Asynchroniczność pomaga przy wielu wywołaniach i wymaga limitu.

Strumień Messages API płynie w jedną stronę. Websocket działa w obie. Webhook sam zgłasza zdarzenie.

Prompty i ewaluacje są w repozytorium, sekretów w nim nie ma.

Małe pull requesty, przegląd człowieka, ewaluacja w CI.

Refaktoryzacja nie zmienia zachowania i wymaga testów.

API widzi tylko to, co wyślesz.
