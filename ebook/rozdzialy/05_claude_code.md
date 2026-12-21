# Rozdział piąty. Claude Code

Ten rozdział odpowiada na pytanie: jak skonfigurować Claude Code, żeby pracował przewidywalnie i bezpiecznie, w pojedynkę i w zespole? Osobna domena Claude Code to tylko trzy procent, ale konfiguracja, hooki i rozszerzenia wracają w pytaniach z integracji, narzędzi i bezpieczeństwa.

## Część pierwsza. Wykład

### Zbadaj, zaplanuj, zakoduj

Zalecany sposób pracy ma cztery kroki. Explore, czyli zbadaj: Claude czyta potrzebne pliki i niczego nie zmienia. Plan, czyli zaplanuj: przedstawia plan, a ty go oceniasz. Code, czyli zakoduj: wprowadza zmiany i sprawdza je testami. Na końcu commit.

Pominięcie dwóch pierwszych kroków kończy się często dobrze napisanym rozwiązaniem niewłaściwego problemu. Przy drobnej poprawce literówki plan nie jest potrzebny. Przy zmianie w wielu plikach jest.

Największa dźwignia jakości to weryfikacja. Daj Claude testy, oczekiwany wynik albo zrzut ekranu do porównania. Bez tego jedynym sprawdzeniem jesteś ty.

### Tryby uprawnień

Tryb domyślny pyta o zgodę przed edycją i ryzykownym poleceniem. Tryb accept edits sam przyjmuje edycje plików, ale o pozostałe ryzykowne akcje pyta. Tryb plan tylko czyta i planuje. Tryb auto używa klasyfikatora, który zatwierdza lub blokuje akcje. Tryb bypass permissions pomija pytania i nadaje się wyłącznie do odizolowanego kontenera, bez cennych danych i sekretów.

Do tego dochodzą reguły: allow, czyli zezwól, ask, czyli zapytaj, i deny, czyli zabroń. Reguła wskazuje narzędzie i opcjonalnie wzorzec, na przykład konkretne polecenie testów. Zakaz zawsze wygrywa z zezwoleniem.

Uważaj na zbyt szerokie reguły. Zezwolenie na wszystkie polecenia git obejmuje też wymuszone wypchnięcie i twardy reset. Lepiej zezwolić na status, różnice i historię, a o resztę pytać.

### Hierarchia ustawień

Ustawienia pochodzą z kilku miejsc i mają ustaloną kolejność ważności. Najwyżej stoją ustawienia zarządzane przez organizację, czyli managed settings. Potem argumenty wiersza poleceń. Potem lokalne ustawienia projektu, osobiste i niewysyłane do repozytorium. Potem wspólne ustawienia projektu, zapisane w repozytorium. Najniżej ustawienia użytkownika dla wszystkich projektów.

Wynika z tego praktyczna wskazówka. Zasada, której nikt nie może obejść, trafia do ustawień zarządzanych. Zasada zespołu do wspólnych ustawień projektu. Prywatne preferencje do lokalnych albo użytkownika.

### Plik CLAUDE

Plik CLAUDE, z rozszerzeniem em de, to trwały kontekst projektu, wczytywany na początku sesji. Może istnieć na poziomie użytkownika, projektu i podkatalogu. Plik z podkatalogu ładuje się dopiero wtedy, gdy Claude pracuje w tym miejscu. Jeden plik może importować inny za pomocą znaku małpy i ścieżki.

Zapisujesz w nim to, czego nie da się łatwo odgadnąć z kodu: polecenia budowania i testów, zasady stylu, decyzje architektoniczne, znane pułapki. Trzymasz go krótko, bo każda linia zajmuje kontekst w każdej sesji. Plik na dwa tysiące linii sprawia, że ważne zasady giną. Polecenie init przygotowuje pierwszą wersję.

Instrukcje dla wybranych części projektu można wydzielić do plików reguł w osobnym katalogu. Regułę można powiązać z wzorcem ścieżek, na przykład tylko dla plików z testami. Wtedy ładuje się tylko tam, gdzie ma sens.

### Hooki

Hook to polecenie, które Claude Code uruchamia automatycznie przy określonym zdarzeniu. Tu leży najważniejsze rozróżnienie tego rozdziału. Plik CLAUDE to wskazówki, których model zwykle słucha. Hook to mechanizm, który uruchamia się zawsze.

Pre tool use działa przed użyciem narzędzia i może je zablokować. Post tool use działa po użyciu. Nadaje się do formatowania, sprawdzania i zapisu, ale niczego już nie zatrzyma, bo akcja się wykonała. User prompt submit działa, gdy użytkownik wyśle polecenie. Session start działa na początku sesji i może dodać kontekst. Stop działa, gdy Claude chce skończyć, i może kazać kontynuować, na przykład dopóki testy nie przejdą.

Kod wyjścia dwa oznacza blokadę, a komunikat z wyjścia błędów trafia do Claude jako wyjaśnienie. Dzięki temu model może poprawić działanie, zamiast powtarzać tę samą próbę.

### Subagenci, skille, komendy i pluginy

Subagent to pomocnik z własnym oknem kontekstu, własnym promptem i własnym zestawem narzędzi. Definiuje się go w pliku w katalogu agents. Jeśli nie wymienisz narzędzi, odziedziczy wszystkie. Subagentowi do przeglądu kodu dajesz więc jawnie tylko odczyt.

Skill to folder z plikiem opisującym procedurę i z opcjonalnymi skryptami. Działa zasada progressive disclosure, czyli stopniowego odsłaniania. W kontekście stale jest tylko nazwa i opis, a pełna treść ładuje się dopiero wtedy, gdy jest potrzebna. Opis decyduje o tym, czy skill zostanie użyty, więc musi mówić, co robi i kiedy.

Slash command, czyli komenda z ukośnikiem, to zapisany prompt, który uruchamia użytkownik. Może przyjmować argumenty.

Plugin to paczka, która łączy komendy, skille, subagentów, hooki i serwery MCP. Służy do rozpowszechniania sprawdzonego zestawu w zespole, przez marketplace, czyli katalog pluginów.

### Zarządzanie sesją

Polecenie clear czyści kontekst i pasuje między niezwiązanymi zadaniami. Polecenie compact streszcza rozmowę i pozwala kontynuować to samo zadanie. Punkty kontrolne pozwalają cofnąć edycje plików, ale nie cofną skutków zewnętrznych, takich jak zapis do bazy czy wdrożenie. Nie zastępują też systemu git.

Kilka sesji równoległych powinno pracować na osobnych kopiach roboczych, czyli git worktree, żeby nie nadpisywać sobie plików.

### Tryb bez interfejsu

Claude Code można uruchomić bez rozmowy, jednym poleceniem z opcją print. To tryb headless, przydatny w skryptach i w systemach ciągłej integracji. Wynik można odebrać w formacie JSON. Dozwolone narzędzia ustawiasz z góry i wąsko, bo nikt nie odpowie na pytanie o zgodę.

### Gdzie postawić człowieka

Przegląd człowieka stawiasz tam, gdzie błąd jest drogi albo nieodwracalny: scalenie zmian, wdrożenie, usuwanie danych, wysyłka na zewnątrz, wydawanie pieniędzy. Tanie i odwracalne kroki automatyzujesz. Jeśli o zgodę trzeba prosić przy każdej drobnostce, ludzie zaczynają klikać bez czytania.

## Część druga. Pułapki

Pierwsza pułapka: jeszcze mocniejsze zdanie w pliku CLAUDE, gdy coś ma się dziać zawsze.

Druga pułapka: post tool use do zapobiegania szkodom.

Trzecia pułapka: tryb bypass na zwykłym laptopie, bo pytania przeszkadzają.

Czwarta pułapka: lokalne zezwolenie jako sposób na obejście zakazu organizacji.

Piąta pułapka: cała dokumentacja projektu w pliku CLAUDE.

Szósta pułapka: subagent bez listy narzędzi uznany za bezpieczny.

Siódma pułapka: punkty kontrolne traktowane jako kopia zapasowa wszystkiego.

Jak rozpoznać typ pytania? Słowa zawsze i bez wyjątku kierują do hooka albo reguły zakazu. Słowa wskazówka i styl do pliku CLAUDE. Powtarzalna procedura ładowana w razie potrzeby to skill. Osobny kontekst to subagent. Rozpowszechnienie w wielu zespołach to plugin.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Formatowanie, które czasem się nie dzieje

System ciągłej integracji odrzuca niesformatowany kod. Plik CLAUDE mówi, żeby zawsze uruchamiać formater po edycji, a mimo to jedna sesja na dziesięć zostawia niesformatowane pliki. Zespół chce, żeby działo się to po każdej edycji, bez wyjątku.

Odpowiedź: hook post tool use dopasowany do narzędzi edycji. Tutaj działanie po fakcie jest właśnie tym, czego trzeba. Powtórzenie zasady wielkimi literami niczego nie gwarantuje.

### Scenariusz drugi. Strażnik, który przychodzi za późno

Inny zespół użył post tool use, żeby zablokować niebezpieczne polecenia powłoki. Destrukcyjne polecenie i tak uszkodziło pliki.

Przyczyna: hook uruchomił się po wykonaniu. Blokadę daje pre tool use z kodem wyjścia dwa albo reguła zakazu. Zestaw te dwa scenariusze. Ten sam hook jest dobry do formatowania i zły do ochrony.

### Scenariusz trzeci. Prywatne zezwolenie i zakaz firmy

W lokalnych ustawieniach ktoś zezwolił na rekurencyjne usuwanie plików. Zasady organizacji tego zabraniają. Claude próbuje usunąć katalog z plikami budowania.

Polecenie zostanie zablokowane. Ustawienia zarządzane mają pierwszeństwo, a zakaz wygrywa z zezwoleniem.

### Scenariusz czwarty. Nie kończ, dopóki testy nie przejdą

Zespół chce, żeby Claude nie kończył pracy z czerwonymi testami. Prośba w prompcie działa tylko czasami.

Właściwy mechanizm to hook stop, który uruchamia testy i przy niepowodzeniu blokuje zakończenie, podając powód. Warto dodać limit prób, żeby niemożliwe do naprawienia testy nie stworzyły pętli bez końca.

### Scenariusz piąty. Stary moduł bankowy

Bank przenosi czterdzieści tysięcy linii starego kodu do Javy. Nie ma testów, autorzy odeszli, a wyniki muszą się zgadzać co do grosza. Padł pomysł, żeby Claude przepisał wszystko w jeden weekend.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsza: opisać obecne zachowanie i utrwalić je testami charakteryzującymi, które zapisują prawdziwe wyniki starego kodu. Druga: przenosić małe części i każdą sprawdzać tymi testami. Przepisanie na raz nie zostawia sposobu, żeby znaleźć źródło różnicy.

## Część czwarta. Powtórka

Najpierw zbadaj, potem zaplanuj, potem zakoduj. Zawsze daj sposób weryfikacji.

Zakaz wygrywa z zezwoleniem. Kolejność ustawień: zarządzane, wiersz poleceń, lokalne, projektowe, użytkownika.

Plik CLAUDE to krótkie wskazówki. Hook to egzekwowanie.

Pre tool use blokuje, post tool use reaguje, stop pilnuje zakończenia. Kod wyjścia dwa oznacza blokadę.

Subagent izoluje kontekst, skill opisuje procedurę, komendę uruchamia użytkownik, plugin pakuje całość.

Clear między zadaniami, compact w trakcie jednego.

Tryb bypass tylko w izolacji. Człowiek tam, gdzie błąd jest nieodwracalny.
