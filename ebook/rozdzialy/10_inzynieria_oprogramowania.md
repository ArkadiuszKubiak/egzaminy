# Rozdział dziesiąty. Podstawy inżynierii oprogramowania

Ten rozdział zbiera ogólną wiedzę programistyczną, o którą pyta egzamin. Daje ona ponad siedem procent punktów. Jeśli programujesz na co dzień, potraktuj go jako przypomnienie. Każdy temat od razu łączymy z Claude.

## REST i HTTP

Zacznijmy od sposobu, w jaki programy rozmawiają przez sieć. Wiele interfejsów działa w stylu REST. Dane mają adresy, a czynność wskazuje metoda. Metoda get odczytuje, a post tworzy coś nowego albo uruchamia operację. Metoda put zastępuje całość, patch zmienia część, a delete usuwa. Żądanie do Claude to właśnie post. Klucz wysyłasz w nagłówku, nigdy w adresie, bo adresy trafiają do logów.

Metody różnią się też tym, co się stanie po powtórzeniu żądania. Get, put i delete można powtórzyć bez dodatkowego skutku. Post zwykle nie, bo drugie wywołanie utworzy drugi obiekt. Dlatego podwójny zwrot pieniędzy z rozdziału siódmego wymagał osobnego klucza.

## JSON i schematy

Żądania i odpowiedzi mają swój format. Najczęściej jest to JSON, czyli tekst, w którym dane są zapisane jako nazwane pola z wartościami. Jak te dane mają wyglądać, opisuje schemat, po angielsku JSON Schema. Mówi, jakie są pola, jakich typów i które są wymagane. Claude używa takich schematów w narzędziach i w odpowiedziach o ustalonej strukturze.

Odebrane dane czytaj gotową funkcją do JSON, a nie wyszukiwaniem w tekście. Potem zadaj trzy pytania. Czy składnia jest poprawna? Czy dane zgadzają się ze schematem? Czy wartości mają sens dla firmy? Nowe, nieznane pole nie powinno psuć twojego kodu, bo interfejsy z czasem się rozrastają.

## Wiele wywołań naraz

Jedno żądanie do modelu trwa kilka sekund, a program przez ten czas głównie czeka. Programowanie asynchroniczne pozwala mu w tym czasie robić coś innego. W Pythonie służą do tego słowa async i await oraz asynchroniczna wersja klienta. Zysk pojawia się dopiero przy wielu niezależnych wywołaniach. Pojedyncze wywołanie nie przyspieszy.

Uważaj na zwykłe, blokujące wywołanie w kodzie asynchronicznym. Zatrzymuje ono całą aplikację, a nie tylko jedno zadanie.

### Przypadek. Dwieście recenzji po kolei

Skrypt analizuje dwieście recenzji, jedną po drugiej, po trzy sekundy każda. Trwa to dziesięć minut, a menedżer czeka przed ekranem. Zespół uruchomił więc wszystkie naraz i dostał błędy czterysta dwadzieścia dziewięć. Jak przyspieszyć pracę bez błędów?

### Rozwiązanie

Uruchamiać równolegle, ale z ograniczeniem, na przykład dziesięć wywołań naraz. Służy do tego semafor, czyli licznik, który przepuszcza tylko określoną liczbę zadań. Czas spadnie do około minuty. Gdyby nikt nie czekał, lepsza byłaby paczka.

## Dane, które przychodzą z czasem

Nie zawsze pytasz i od razu dostajesz całą odpowiedź. Gdy dane pojawiają się stopniowo, masz trzy sposoby. Pierwszy sposób to zdarzenia wysyłane przez serwer, po angielsku server sent events. Płyną w jedną stronę, od serwera do klienta. Tak działa strumieniowanie odpowiedzi Claude. Drugi sposób to websocket, czyli stałe połączenie w obie strony. Pasuje do rozmowy głosowej albo wspólnej edycji. Trzeci sposób to webhook. Serwer sam wywołuje twój adres, gdy coś się stanie, więc nie musisz ciągle pytać.

## Git i przegląd kodu

Od programów przejdźmy do ludzi, którzy je piszą. Historię ich zmian zapisuje git. Pracujesz na osobnej gałęzi, zapisujesz małe zmiany z jasnym opisem, a potem przez pull request prosisz o przegląd. Nie przepisuj wspólnej historii. Błędną zmianę bezpieczniej wycofać nowym zapisem.

Przegląd kodu, po angielsku code review, ma znaleźć błędy i podzielić się wiedzą w zespole. Styl i formatowanie sprawdza automat, żeby ludzie mogli skupić się na logice. Kod napisany przez Claude przechodzi taki sam przegląd jak każdy inny. Odpowiada za niego osoba, która go zatwierdza. Wcześniej może go przejrzeć subagent, który nie widział, jak kod powstawał. Nie zastąpi on jednak człowieka przy ważnych zmianach.

### Przypadek. Wielki pull request od agenta

Agent przygotował jedną zmianę obejmującą sto dwadzieścia plików. Jest w niej przebudowa kodu, nowa funkcja i aktualizacja bibliotek. Wszystkie testy przechodzą. Co zrobić z taką zmianą?

### Rozwiązanie

Podzielić ją na trzy: osobno biblioteki, osobno przebudowa, osobno nowa funkcja. Każdą da się wtedy naprawdę przeczytać i w razie potrzeby wycofać. Testy, które przechodzą, nie wystarczą, bo sprawdzają tylko to, co ktoś przewidział.

## Testy

Testy nie zastąpią przeglądu, ale bez nich trudno cokolwiek bezpiecznie zmienić. Tworzą piramidę. Na dole jest dużo testów jednostkowych, które szybko sprawdzają małe fragmenty. Wyżej są testy integracyjne, które sprawdzają współpracę części. Na szczycie jest kilka testów całej ścieżki użytkownika.

W teście jednostkowym nie wywołujesz prawdziwego modelu, tylko atrapę, która zwraca gotową odpowiedź. Test jest wtedy szybki, darmowy i zawsze daje ten sam wynik. Jakość odpowiedzi modelu mierzy ewaluacja. Potrzebujesz obu.

Możesz też najpierw napisać test, a dopiero potem kod. Po angielsku to test driven development. Pasuje do pracy z Claude, bo test jest jasnym celem. Pilnuj tylko, żeby agent nie zmienił testu, zamiast naprawić kod.

Testy uruchamia automat przy każdej zmianie. Nazywa się to ciągłą integracją, w skrócie CI. Drugi skrót, CD, oznacza ciągłe dostarczanie, czyli przygotowanie sprawdzonej wersji do wdrożenia. W projekcie z modelem ten sam automat uruchamia ewaluację. Zmiana promptu, która obniża wynik poniżej progu, nie przechodzi.

## Przebudowa kodu

Testy są szczególnie ważne przy refaktoryzacji, czyli zmianie budowy kodu bez zmiany jego działania. To one potwierdzają, że nic się nie zepsuło. Drobną zmianę, na przykład lepszą nazwę, robisz od ręki. Dużą refaktoryzację dzielisz na etapy, które można osobno sprawdzić i wycofać. Nie łączysz jej z nową funkcją, bo nie będzie wiadomo, skąd wziął się błąd.

### Przypadek. Stary moduł bankowy

Bank przenosi czterdzieści tysięcy linii starego kodu do Javy. Testów nie ma, autorzy odeszli, a wyniki muszą się zgadzać co do grosza. Ktoś proponuje, żeby Claude przepisał wszystko w jeden weekend. Jakie dwa kroki będą lepsze?

### Rozwiązanie

Pierwszy krok to utrwalenie obecnego zachowania testami charakteryzującymi. Zapisują one prawdziwe wyniki starego kodu, nawet te dziwne. Drugi krok to przenoszenie kodu małymi częściami i sprawdzanie każdej tymi testami. Po przepisaniu wszystkiego naraz nikt nie znajdzie źródła różnicy.

## Budowa aplikacji z Claude

Dobrze ułożony kod rzadziej wymaga przebudowy, więc od początku trzymaj się kilku zasad. Kod, który rozmawia z modelem, trzymaj w jednym miejscu. Zmiana modelu albo platformy dotyczy wtedy tylko tego miejsca. Prompty trzymaj poza logiką programu, a ustawienia w konfiguracji.

Wolne zadania kieruj do kolejki. Użytkownik od razu dostaje potwierdzenie, a praca trwa w tle.

## Aplikacja Claude, Claude Code i API

Zostało jedno rozróżnienie, które często zaskakuje. Z Claude możesz korzystać w gotowej aplikacji, w Claude Code albo przez API. Gotowe produkty dodają modelowi własne instrukcje, pamięć i narzędzia. Claude Code czyta na przykład plik CLAUDE. Przez API model dostaje tylko to, co mu wyślesz.

### Przypadek. Działa w aplikacji, nie działa w kodzie

Zespół dopracował prompt w aplikacji Claude, w projekcie z instrukcjami i dołączonymi dokumentami. Potem przeniósł sam prompt do swojego programu. Odpowiedzi są teraz ogólne i nie zawierają danych firmy. Co zginęło po drodze?

### Rozwiązanie

Zginęły instrukcje i dokumenty z projektu, bo API o nich nie wie. Trzeba przekazać je jawnie. Zasady trafiają do promptu systemowego, a dokumenty do wiadomości albo do wyszukiwarki, z której korzysta model.

## Na koniec rozdziału

Dobre nawyki nie zmieniają się, gdy w projekcie pojawia się model. Małe zmiany, testy i przegląd działają tak samo jak wcześniej, tylko obok testów stoi jeszcze ewaluacja. To był ostatni rozdział z wiedzą. Zostało krótkie zakończenie o tym, jak czytać pytania na egzaminie.
