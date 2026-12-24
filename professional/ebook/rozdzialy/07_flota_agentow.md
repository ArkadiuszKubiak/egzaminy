# Rozdział siódmy. Agenci w zespole programistów

Jeden programista z Claude Code to prosta sprawa. Trzystu programistów i dziesiątki agentów pracujących dzień i noc to już organizacja, którą trzeba dobrze ułożyć. W tym rozdziale zobaczysz, jak sprawić, żeby agenci dostarczali dobry kod, a nie bałagan.

## Agent, który sam się sprawdza

Zacznijmy od jednego agenta i od najczęstszego kłopotu. Agent pisze kod, a potem oznajmia, że gotowe. Skąd ma wiedzieć, że kod działa? Najskuteczniejsza metoda w tej dziedzinie to danie agentowi sposobu, żeby mógł to sprawdzić. Po angielsku nazywa się to feedback loop, czyli pętla informacji zwrotnej. Agent uruchamia testy, widzi błąd, poprawia go i uruchamia testy ponownie. Bez tej pętli tylko zgaduje.

W praktyce wpisujesz do pliku CLAUDE, jakimi poleceniami uruchamia się testy i sprawdzanie typów. Dopisujesz te polecenia do dozwolonych, żeby agent nie pytał o zgodę za każdym razem. Jeśli zmiana dotyczy wyglądu strony, dajesz mu przeglądarkę, w której zrobi zrzut ekranu. Możesz też zacząć od napisania testu, który opisuje cel, a agent pracuje, aż test przejdzie. Hook stop z rozdziału piątego dopilnuje, żeby nie skończył za wcześnie.

Agent może jednak pójść na skróty i zamiast naprawić kod, usunąć test. Dlatego zmiany w testach przeglądasz osobno, a system może blokować usunięcie testu.

Złe odpowiedzi proponują tu trzy rzeczy. Każą agentowi sprawdzić kod w myślach. Każą użyć najdroższego modelu. Albo każą człowiekowi czytać każdą linię, zanim zostanie zapisana. Dwie pierwsze to nadal zgadywanie, a trzecia nie zadziała, gdy agentów jest wielu.

## Jak prowadzić długą sesję

Nawet agent, który sam się sprawdza, potrzebuje prowadzenia, gdy zadanie jest duże. Zacznij wtedy od trybu plan. Agent opisuje, co zamierza zrobić, i dopiero po uzgodnieniu zaczyna pisać. Podaj mu od razu cel, ograniczenia, nazwy plików i warunek ukończenia.

Gdy w trakcie pracy widzisz, że agent idzie w złą stronę, nie czekaj. Klawisz Escape przerywa pracę. Polecenie rewind cofa rozmowę i kod do wcześniejszego punktu. To bezpieczniejsze niż twarde cofnięcie w gicie, które usunęłoby także inne niezapisane zmiany.

Pilnuj też długości rozmowy. Taka, która ciągnie się od trzech dni, jest wolna, droga i pełna nieaktualnych ustaleń. Między niepowiązanymi zadaniami czyścisz ją poleceniem clear. W trakcie długiego zadania skracasz ją do streszczenia poleceniem compact. To, co ma przetrwać, zapisujesz w pliku.

## Kilka sesji naraz

Umiesz już poprowadzić jedną sesję. Możesz też uruchomić ich kilka jednocześnie, każdą do osobnego zadania. Nie myl takich sesji z subagentami. Subagent pracuje wewnątrz jednej sesji i oddaje jej wynik. Osobne sesje to niezależne prace, a każdą z nich kierujesz bezpośrednio.

Ile sesji warto uruchomić? Granicą nie jest komputer, tylko człowiek, który musi sprawdzić wyniki. Dwanaście sesji nie da trzy razy więcej gotowych zmian niż cztery, jeśli nikt nie nadąża z przeglądem.

### Przypadek. Cztery sesje w jednym katalogu

Zespół uruchamia cztery sesje Claude Code w tym samym repozytorium. Każda naprawia inny błąd, ale wszystkie pracują w jednym katalogu. Nadpisują sobie pliki i psują sobie nawzajem testy. Wszystkie potrzebują tego samego pliku CLAUDE i wspólnych ustawień. Jak to ułożyć?

### Rozwiązanie

Każda sesja dostaje osobny katalog roboczy i osobną gałąź tego samego repozytorium. Git ma do tego gotowy mechanizm o nazwie worktree. Wspólny plik CLAUDE i ustawienia leżą w repozytorium, więc pojawią się w każdym katalogu. Prośba, żeby sesje nie ruszały cudzych plików, niczego by nie rozdzieliła.

## Claude jako recenzent

Skoro przegląd zmian zajmuje ludziom najwięcej czasu, Claude może im w nim pomóc. Czyta wtedy pull requesty i szuka błędów. Taka recenzja ma wartość, gdy jest krótka. Trzydzieści uwag o odstępach i nazwach sprawi, że nikt nie przeczyta tej jednej, która mówi o prawdziwym błędzie. Dlatego ustalasz, co recenzent ma pomijać, i prosisz o kilka najważniejszych uwag z nazwą pliku i numerem linii.

Ważne jest też, kto recenzuje. Kod powinien oceniać ktoś inny niż autor. Osobna sesja, która nie zna toku myślenia autora, zauważy więcej niż agent czytający własną pracę. Agent nigdy też nie zatwierdza ani nie włącza własnych zmian. Zmiany napisane przez agenta przechodzą te same testy i ten sam przegląd co zmiany napisane przez ludzi. Anthropic ma też gotową usługę o nazwie Code Review, która recenzuje pull requesty automatycznie. Jej uwagi są dodatkowym głosem i nie zastępują zgody człowieka.

### Przypadek. Recenzent na okresie próbnym

Sklep internetowy chce, żeby Claude recenzował każdą zmianę. Kierownicy boją się, że zasypie zespół drobiazgami albo przeoczy ważne błędy. Chcą dowodów, zanim jego głos zacznie się liczyć. Firma ma historię zmian z sześciu miesięcy i wie, które z nich później spowodowały błędy. Jakie dwa kroki dadzą te dowody?

### Rozwiązanie

Najpierw recenzent pracuje w trybie cienia. Zapisuje uwagi prywatnie i nikt poza zespołem oceniającym ich nie widzi. Potem jego uwagi porównuje się z recenzjami ludzi i ze znanymi błędami. Wychodzą z tego dwie liczby: ile uwag było przydatnych i ile prawdziwych błędów udało się złapać.

Co zrobić z takim wynikiem? Załóżmy, że Claude dobrze ocenia aktualizacje bibliotek, dokumentację i same testy, a gorzej kod logowania i płatności. Sklep dzieli wtedy pracę według ryzyka. W prostych zmianach wystarczy recenzja Claude, a wrażliwe zatwierdzają ludzie.

## Claude w GitHub Actions

Recenzja nie musi czekać, aż ktoś ją włączy. GitHub Actions to system, który uruchamia zadania automatycznie, gdy coś zmieni się w repozytorium. Claude Code można do niego podłączyć. Wystarczy wtedy wspomnieć Claude w komentarzu, a przygotuje poprawkę albo odpowie na pytanie.

Pytania o tę integrację dotyczą zwykle trzech spraw. Pierwsza sprawa to klucz. Trzymasz go w sekretach repozytorium, a nigdy w pliku konfiguracji, nawet gdy repozytorium jest prywatne. Druga sprawa to uprawnienia. Zadanie dostaje tylko te, których potrzebuje, a w publicznym repozytorium uruchamiać je mogą wyłącznie zaufane osoby. Obcy komentarz może przecież zawierać wstrzyknięte polecenie. Trzecia sprawa to koszt. Zadanie startuje przy ważnych zdarzeniach, na przykład po dodaniu etykiety, a nie po każdej drobnej zmianie. Do tego ma limit kroków.

## Praca bez interfejsu i według harmonogramu

GitHub Actions to tylko jedno z miejsc, w których Claude Code pracuje sam. Można go uruchomić z dowolnego programu, bez okna i bez rozmowy. Ten tryb nazywa się po angielsku headless. Podajesz polecenie, a wynik odbierasz w formacie JSON, który łatwo przetworzyć w skrypcie. Odczytywanie zwykłego tekstu z ekranu jest zawodne, bo jego wygląd może się zmienić. Nikt nie odpowie tu na pytania agenta, więc z góry ustalasz dozwolone narzędzia i limit kroków. Jeśli budujesz własną usługę, te same możliwości daje biblioteka o nazwie Agent SDK.

W tym trybie dobrze działają zadania powtarzalne: aktualizacja bibliotek, nocne sprawdzanie bezpieczeństwa, szkic opisu nowej wersji. Uruchamia je harmonogram na serwerze albo w chmurze, a nie laptop jednego programisty.

Dobre zadanie cykliczne ma trzy cechy. Po pierwsze, można je bezpiecznie powtórzyć. Drugi przebieg poprawia istniejący pull request, zamiast tworzyć kolejny. Po drugie, odzywa się tylko wtedy, gdy trzeba coś zrobić. Agent, który co noc pisze, że nic się nie zmieniło, szybko zostanie wyciszony. Po trzecie, ma właściciela, który patrzy na wyniki i koszt. Zabezpieczenia są takie same jak dla każdego agenta bez nadzoru.

## Porządek w narzędziach zespołu

Im więcej agentów, tym więcej dodatków do nich. Gdy każdy może dodać własny skill, polecenie albo serwer MCP, po pół roku nikt nie wie, czego używać. Ludzie się gubią, a model też, bo podobne opisy konkurują ze sobą.

Pomagają zwykłe zasady pracy z kodem. Dostosowania leżą w repozytorium, każda zmiana przechodzi przegląd, a każdy element ma właściciela. Co jakiś czas sprawdzasz, co jest używane, łączysz podobne rzeczy i usuwasz resztę. Dokładanie nowych poleceń na każdy brakujący przypadek tylko powiększa bałagan.

### Przypadek. Czterdzieści siedem serwerów MCP

W firmie z sześciuset inżynierami każdy zespół dodaje serwery MCP, jakie chce. Audyt znalazł ich czterdzieści siedem. Trzy z nich nie są już rozwijane, a mają szeroki dostęp do plików i sieci. Dwa inne robią prawie to samo. Szef bezpieczeństwa chce kontroli, ale nie chce blokować zespołów, które potrzebują nowych połączeń. Co wybrać?

### Rozwiązanie

Firma tworzy centralną listę dozwolonych serwerów, której pilnują ustawienia zarządzane. Każdy serwer ma właściciela i datę następnego przeglądu. Obok działa prosta droga zgłaszania nowych. Całkowity zakaz skłoniłby ludzi do szukania obejść. Z kolei lista na firmowej stronie nikogo by nie zatrzymała.

## Czy agenci naprawdę pomagają

Agenci pracują, a porządek jest utrzymany. Po kilku miesiącach ktoś jednak zapyta, czy było warto. Następny przypadek pokazuje, jakie liczby na to odpowiadają.

### Przypadek. Pytanie dyrektora finansowego

Bank dał Claude Code trzystu programistom. Wykres pokazuje, że szybko rośnie liczba linii napisanych przez agenta i liczba sesji. Dyrektor finansowy pyta o coś innego: czy bank dostarcza lepsze oprogramowanie i czy robi to szybciej. Jak mu odpowiedzieć?

### Rozwiązanie

Linie kodu i sesje mówią tylko, że narzędzie jest używane. Odpowiedź daje porównanie wyników sprzed wdrożenia i po nim. Jak długo zmiana czeka, zanim trafi do klientów? Jaka część zmian powoduje awarię? Ile błędów wychodzi dopiero w produkcji? Najlepiej porównać też zespoły, które już używają agenta, z tymi, które jeszcze go nie mają.

## Na koniec rozdziału

W tej dziedzinie wygrywa odpowiedź, w której agent ma się czym sprawdzić, pracuje we własnym katalogu, a o włączeniu ważnych zmian decyduje człowiek. Został ostatni duży temat: ile to wszystko kosztuje i dlaczego trwa tak długo.
