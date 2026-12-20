# Rozdział siódmy. Operacje na flocie agentów w dostarczaniu oprogramowania

Ten rozdział odpowiada na pytanie: jak prowadzić wiele agentów programistycznych naraz, w zespole i w firmie, tak żeby dostarczały dobry kod, a nie chaos. Omówimy równoległe sesje, pętlę informacji zwrotnej, recenzje pull requestów, integrację z GitHub Actions, tryb bez interfejsu i harmonogramy, sterowanie długimi sesjami oraz zarządzanie dostosowaniami.

## Część pierwsza. Wykład

### Pętla informacji zwrotnej

Zacznę od tematu, który jest najczęstszą poprawną odpowiedzią w tej domenie. Agent programistyczny staje się niezawodny, gdy ma sposób, żeby sam sprawdzić swoją pracę. Testy, sprawdzanie typów, linter, build, uruchomienie aplikacji, zrzuty ekranu z automatyzacji przeglądarki, logi. Z pętlą informacji zwrotnej agent iteruje, aż sprawdzenie przejdzie. Bez niej zgaduje.

Jak to zrobić w praktyce. Polecenia testów, typów, lintera i buildu wpisujesz do pliku CLAUDE, na przykład: przed zakończeniem uruchom testy i sprawdzanie typów. Te polecenia dopuszczasz w regułach uprawnień, żeby agent nie pytał za każdym razem. Przy jasnym celu najpierw piszesz test opisujący oczekiwane zachowanie, czyli pracujesz metodą TDD. Dla interfejsu użytkownika dajesz agentowi zrzuty ekranu przez automatyzację przeglądarki. Możesz też ustawić hook stop, który uruchamia testy i blokuje zakończenie pracy, dopóki nie przechodzą, oczywiście z limitem iteracji.

Sprawdzasz też samo sprawdzenie. Agent nie może zaliczyć przez osłabienie kontroli: usunięcie testów, dodanie pominięć, poluzowanie asercji albo typów. Zmiany w testach przeglądasz osobno, a CI może blokować usunięte testy i nowe pominięcia.

Złe odpowiedzi w tej kategorii to: poproś agenta, żeby sprawdził kod w myślach, użyj najdroższego modelu z maksymalnym wysiłkiem, albo niech człowiek przegląda każdą linię przed zapisem. Pierwsze dwie dalej są zgadywaniem, a trzecia się nie skaluje.

### Równoległe sesje i subagenci

Możesz uruchomić kilka sesji Claude Code naraz, każdą na niezależnym zadaniu. Warunek: każda sesja pracuje we własnym git worktree, czyli osobnym katalogu roboczym z własną gałęzią z tego samego repozytorium. Wtedy sesje nie nadpisują sobie plików ani nie psują sobie uruchomień testów, a zmiany łączy się przez pull requesty. Plik CLAUDE i wspólne ustawienia są zatwierdzone w repozytorium, więc każdy worktree ma tę samą konfigurację. Prośba w prompcie, żeby sesje nie ruszały cudzych plików, nie izoluje stanu.

Subagenci to coś innego. Żyją wewnątrz jednej sesji, mają izolowany kontekst i zwracają podsumowanie rodzicowi. Nadają się do zadań pobocznych, takich jak badanie albo recenzja. Równoległe sesje to niezależne strumienie pracy, którymi zarządzasz ty, na przykład osobne funkcje albo osobne błędy. Sesje w chmurze i zadania w tle pozwalają pracy toczyć się bez twojego terminala.

Wąskim gardłem jest człowiek. Ograniczeniem jest twoja zdolność do przeglądania wyników. Wybierasz zadania dobrze opisane i weryfikowalne, przeglądasz je partiami i nie uruchamiasz więcej sesji, niż jesteś w stanie sprawdzić. Dwanaście sesji naraz nie daje czterech razy więcej scalonych zmian, tylko zatkaną kolejkę recenzji.

### AI w recenzjach pull requestów

Claude może recenzować pull requesty pod kątem poprawności, bezpieczeństwa, przypadków brzegowych i zgodności z konwencjami, odpowiadać na komentarze i poprawiać zgłoszone problemy. Odpowiedzialność za decyzję o scaleniu zostaje przy ludziach.

Liczy się sygnał, a nie szum. Recenzja z trzydziestoma komentarzami o stylu zostanie zignorowana. Konfigurujesz wytyczne recenzji: co jest ważne, a co pomijać, na przykład styl, którego już pilnuje linter. Prosisz o niewiele, ale ważnych, uszeregowanych ustaleń o wysokiej pewności, z plikiem i numerem linii.

Niezależna recenzja jest cenniejsza. Osobna sesja albo osobny agent ze świeżym kontekstem recenzuje lepiej niż agent, który napisał kod i czyta go ponownie.

Pull requesty napisane przez agentów przechodzą te same albo surowsze bramki co pull requesty ludzi: CI i wymagane recenzje. Agent nigdy nie zatwierdza ani nie scala własnego pull requesta, nawet gdy CI jest zielone.

Wdrożenie recenzenta AI też opiera się na dowodach. Najpierw uruchamiasz go w trybie cienia: zapisuje komentarze prywatnie, bez publikowania w pull requestach. Potem porównujesz jego ustalenia z recenzjami ludzi i z błędami, które później wyszły na produkcji. Mierzysz odsetek przydatnych komentarzy i odsetek wyłapanych błędów. Jeśli dane pokazują, że recenzent AI dobrze radzi sobie z niskoryzykownymi kategoriami zmian, takimi jak aktualizacje zależności, dokumentacja czy zmiany tylko w testach, a przeocza problemy w kodzie uwierzytelniania i rozliczeń, to kierujesz recenzje według ryzyka. AI wystarcza tam, gdzie dowody to uzasadniają, a ludzie zostają przy kodzie wrażliwym.

Wpływ wdrożenia agentów mierzysz wynikami dostarczania, a nie aktywnością. Czas od zmiany do produkcji, odsetek nieudanych zmian, błędy, które wyszły na produkcję, porównane przed i po wdrożeniu, najlepiej z grupą porównawczą. Linie kodu wygenerowane przez agenta i liczba sesji mówią o użyciu, a nie o efektach.

### GitHub Actions i automatyczny Code Review

Claude Code ma integrację z GitHub Actions. Instalujesz aplikację GitHub i workflow z akcją Claude Code. Wzmianka małpa claude w zgłoszeniu albo komentarzu pull requesta uruchamia Claude, który implementuje zmianę, odpowiada albo poprawia. Działa na runnerach GitHuba.

Konfiguracja ma kilka zasad. Klucz API albo poświadczenia chmurowe trzymasz w sekretach repozytorium lub organizacji, nigdy w pliku workflow, nawet w prywatnym repozytorium. Token workflow ma minimalne uprawnienia, tylko te, których workflow potrzebuje. Uprawnienia do zapisu wszystkiego, żeby nie było błędów, to zła odpowiedź. Dozwolone narzędzia i maksymalną liczbę tur ustawiasz w workflow. Plik CLAUDE w repozytorium przekazuje konwencje projektu. W publicznym repozytorium komentarze od obcych osób to ryzyko wstrzykiwania poleceń, więc ograniczasz wyzwalanie do zaufanych autorów.

Automatyczny Code Review od Anthropic recenzuje pull requesty i publikuje ustalenia. Zespoły dostrajają go wytycznymi repozytorium i traktują jako dodatkowego recenzenta, a nie zamiennik wymaganej akceptacji człowieka i CI.

Kontrola kosztów polega na wyzwalaniu tylko przy istotnych zdarzeniach, takich jak etykiety, wzmianki i konkretne ścieżki, a nie przy każdym wypchnięciu na każdą gałąź. Do tego limit tur, model i wysiłek dobrane do workflow oraz monitoring wydatków na repozytorium. Własny runner nie zmienia kosztu tokenów.

### Tryb bez interfejsu i harmonogramy

Tryb headless, czyli bez interfejsu, uruchamia Claude Code nieinteraktywnie, z flagą p i promptem. Format wyjścia JSON albo strumień JSON daje wynik do maszynowego przetworzenia. Listy dozwolonych i zakazanych narzędzi, jawny tryb uprawnień i maksymalna liczba tur ograniczają zachowanie, bo nie ma kogo zapytać. Kody wyjścia i JSON pozwalają skryptom i CI reagować na wynik. Parsowanie kolorowego wyjścia terminala to krucha, zła odpowiedź. Agent SDK oferuje tę samą uprząż jako bibliotekę, z hookami, wywołaniami zwrotnymi uprawnień i strumieniem zdarzeń, gdy budujesz własną usługę.

Przebieg bez nadzoru wymaga kontrolowanego środowiska. Kontener albo piaskownica, krótkotrwałe poświadczenia o wąskim zakresie, ograniczenia sieci, wynik jako pull request albo raport, nigdy bezpośrednie wypchnięcie na chronioną gałąź, i logi zachowane do audytu. Flaga pomijająca uprawnienia połączona z długim promptem pełnym zakazów to brak kontroli.

Dobre zadania cykliczne to aktualizacje zależności, triage niestabilnych testów, nocne skany bezpieczeństwa, szkice notatek do wydania, raporty o zaległych zgłoszeniach i sprawdzanie, czy dokumentacja nadąża za kodem. Uruchamiasz je zadaniem harmonogramu w CI, workflow GitHub na harmonogramie, zaplanowanymi zadaniami w chmurze albo zaplanowanymi uruchomieniami agentów zarządzanych. Nie na laptopie jednego programisty.

Dobre zadanie cykliczne jest idempotentne. Ponowny przebieg aktualizuje istniejący pull request na stałej gałęzi, zamiast tworzyć duplikat. Ma jasny wynik: pull request, zgłoszenie albo raport. Ma ograniczony zakres i budżet. Powiadamia tylko wtedy, gdy trzeba działać. Nocny agent, który co noc wysyła wiadomość, nawet gdy nic się nie zmieniło, kończy z wyciszonym kanałem. Każdy przebieg jest monitorowany: sukces, koszt, wynik. I jest właściciel, który przegląda rezultaty.

### Sterowanie długimi sesjami

Przerywasz wcześnie. Gdy podejście wygląda na złe, naciskasz Escape i zmieniasz kierunek. Polecenie rewind, albo podwójny Escape, przywraca wcześniejszy punkt kontrolny kodu i rozmowy. To lepsze niż twardy reset w gicie, który zniszczyłby też inne niezatwierdzone zmiany.

Najpierw plan. Przy dużych zmianach używasz trybu plan, uzgadniasz plan, a potem go wykonujesz. Przy pracy wieloetapowej prowadzisz listę zadań.

Zarządzasz kontekstem. Polecenie clear czyści kontekst między niepowiązanymi zadaniami. Polecenie compact streszcza kontekst w długim zadaniu, opcjonalnie z instrukcją, co zachować. Polecenie context pokazuje zużycie. Trwałą wiedzę trzymasz w pliku CLAUDE albo w plikach notatek, a nie w historii czatu. Sesja ciągnięta przez trzy dni robi się wolna, droga i odwołuje się do nieaktualnych decyzji.

Jesteś konkretny. Jasne cele, ograniczenia, ścieżki plików i kryteria akceptacji zmniejszają dryf w długich sesjach.

### Zarządzanie dostosowaniami

Ustawienia mają warstwy. Na górze ustawienia zarządzane przez firmę i firmowy plik CLAUDE. Potem ustawienia użytkownika. Potem ustawienia projektu: plik ustawień, plik CLAUDE, katalogi agentów, skilli i poleceń oraz konfiguracja serwerów MCP. Na końcu ustawienia lokalne, które nie trafiają do repozytorium. Ustawienia zarządzane mają pierwszeństwo i nie da się ich nadpisać, a reguły odmowy wygrywają.

Dostosowaniami zarządzasz jak kodem. Dostosowania projektu leżą w repozytorium i przechodzą przegląd przez pull requesty, z właścicielami, na przykład przez plik CODEOWNERS na katalogu konfiguracji Claude. Pluginy pochodzą z zatwierdzonych marketplace'ów. Serwery MCP i hooki są na liście dozwolonych. Wersje są przypięte. Strona na wiki z listą zatwierdzonych serwerów niczego nie egzekwuje. Lista dozwolonych w ustawieniach zarządzanych, z właścicielem i datą ponownego przeglądu każdego serwera, plus proces zgłaszania nowych, daje kontrolę bez blokowania zespołów.

Unikasz rozrostu. Zbyt wiele nakładających się skilli, poleceń i agentów myli zarówno ludzi, jak i model. Konsolidujesz, dokumentujesz właścicieli, usuwasz nieużywane i mierzysz, co jest używane. Dodanie trzydziestu nowych poleceń na brakujące przypadki pogłębia chaos. Zablokowanie całego katalogu konfiguracji odbiera wartość.

## Część druga. Pułapki

Pierwsza pułapka: dwie sesje w tym samym katalogu roboczym.

Druga pułapka: agent, który zalicza testy przez ich osłabienie.

Trzecia pułapka: prośba, żeby agent sprawdził kod w myślach, zamiast prawdziwej pętli zwrotnej.

Czwarta pułapka: klucz API wpisany w plik workflow.

Piąta pułapka: workflow z uprawnieniami do zapisu wszystkiego, żeby działało.

Szósta pułapka: agent, który zatwierdza albo scala własne pull requesty.

Siódma pułapka: recenzje pełne komentarzy o stylu.

Ósma pułapka: mierzenie wdrożenia agentów liniami kodu i liczbą sesji.

Dziewiąta pułapka: jedna sesja ciągnięta przez dni z zaśmieconym kontekstem, albo twardy reset zamiast rewind.

Dziesiąta pułapka: każdy zespół dodaje własne skille i polecenia bez przeglądu i właściciela.

Jedenasta pułapka: zadanie cykliczne, które powiadamia przy każdym przebiegu i tworzy duplikaty pull requestów po ponowieniu.

Jak rozpoznać typ pytania. Kod nie działa, agent zgaduje, jakość kierują do pętli informacji zwrotnej. Sesje sobie przeszkadzają kieruje do worktree. Zadanie poboczne w trakcie kieruje do subagenta. Więcej sesji, mniej efektu oznacza, że limitem jest recenzja. Skrypt, CI, co noc kierują do trybu headless z JSON, listą narzędzi, limitem tur i wynikiem jako pull request. Klucz i plik YAML kierują do sekretów. Cała firma i tylko zatwierdzone kierują do ustawień zarządzanych. Bałagan w skillach kieruje do konsolidacji i właścicieli.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Czterdzieści siedem serwerów MCP

Firma z sześciuset inżynierami pozwala zespołom dodawać do Claude Code dowolne serwery MCP. Audyt znalazł czterdzieści siedem różnych serwerów, w tym trzy nieutrzymywane serwery społecznościowe z szerokim dostępem do systemu plików i sieci oraz dwa niemal identyczne duplikaty tej samej wewnętrznej integracji. Szef bezpieczeństwa chce kontroli, ale bez blokowania zespołów, które potrzebują nowych integracji.

Poprawna odpowiedź: centralnie egzekwowana lista dozwolonych, przejrzanych serwerów, każdy z właścicielem i datą ponownego przeglądu, plus proces zgłaszania nowych. Egzekwowanie przez ustawienia zarządzane zatrzymuje nieprzejrzane serwery. Właściciele utrzymują zatwierdzone serwery w dobrym stanie i bez duplikatów. Proces zgłoszeń daje zespołom drogę, zamiast zachęcać do obchodzenia kontroli. Całkowity zakaz albo strona na wiki to dwie skrajności, które egzamin podsuwa jako złe odpowiedzi.

### Scenariusz drugi. Recenzent AI na próbę

Firma e-commerce chce, żeby Claude automatycznie recenzował pull requesty. Liderzy boją się, że zaleje on zmiany mało wartościowymi komentarzami albo przeoczy prawdziwe błędy, i chcą dowodów, zanim jego recenzje zaczną liczyć się do zatwierdzenia. Firma ma sześć miesięcy historii scalonych zmian z powiązanymi zgłoszeniami błędów.

To pytanie typu zaznacz dwie odpowiedzi. Pierwszy krok: uruchomić recenzenta w trybie cienia, zapisując komentarze prywatnie. Drugi krok: porównać jego ustalenia z recenzjami ludzi i powiązanymi błędami, mierząc odsetek przydatnych komentarzy i wyłapanych błędów. To ten sam wzorzec, co przy wdrażaniu nowego modelu: najpierw cień, potem pomiar, potem decyzja.

### Scenariusz trzeci. Czy agenci coś dają

Dyrektor inżynierii w banku ma zaraportować, czy wdrożenie Claude Code dla trzystu programistów poprawiło dostarczanie. Dashboard pokazuje gwałtownie rosnące linie kodu wygenerowane przez agenta i liczbę sesji. Dyrektor finansowy pyta, czy bank dostarcza lepsze oprogramowanie szybciej.

Poprawna odpowiedź: porównać wyniki dostarczania przed i po wdrożeniu: czas od zmiany do produkcji, odsetek nieudanych zmian, błędy, które wyszły na produkcję. Pytanie dotyczy wyników, więc odpowiedź musi opierać się na metrykach wyników, a nie aktywności.

### Scenariusz czwarty. Cztery sesje w jednym checkoucie

Zespół platformowy uruchamia równolegle cztery sesje Claude Code w tym samym repozytorium, żeby naprawić niezależne błędy. Wszystkie pracują w jednym katalogu, nadpisują sobie niezatwierdzone zmiany i psują sobie uruchomienia testów. Każda potrzebuje tego samego zespołowego pliku CLAUDE i wspólnych ustawień.

Poprawna odpowiedź: każda sesja dostaje własny git worktree i gałąź, a plik CLAUDE i wspólne ustawienia są zatwierdzone w repozytorium. Izolacja przez worktree, spójność przez repozytorium.

## Część czwarta. Powtórka

Najważniejsza odpowiedź w tej domenie to pętla informacji zwrotnej: testy, typy, linter, build, zrzuty ekranu, polecenia w pliku CLAUDE, dozwolone w uprawnieniach, hook stop z limitem. I pilnowanie, żeby agent nie osłabiał samej kontroli.

Równoległe sesje pracują w osobnych worktree. Subagenci służą do zadań pobocznych wewnątrz sesji. Wąskim gardłem jest recenzja człowieka.

Recenzje AI dają mało, ale ważnych ustaleń. Niezależna sesja recenzuje lepiej niż autor. Agent nie scala własnych zmian. Recenzenta AI wdrażasz przez tryb cienia i pomiar, a recenzje kierujesz według ryzyka. Wpływ mierzysz wynikami dostarczania.

W GitHub Actions klucz siedzi w sekretach, token ma minimalne uprawnienia, wyzwalanie jest ograniczone do istotnych zdarzeń, a liczba tur ma limit.

Tryb headless to flaga p, wyjście JSON, lista narzędzi, limit tur i wynik jako pull request, w kontrolowanym środowisku. Zadania cykliczne są idempotentne, powiadamiają tylko wtedy, gdy trzeba, i mają właściciela.

Długie sesje sterujesz przez Escape, rewind, tryb plan, clear i compact, a trwałą wiedzę trzymasz w pliku CLAUDE.

Dostosowaniami zarządzasz jak kodem. Ustawienia zarządzane są nadrzędne. Serwery MCP i pluginy są na liście dozwolonych. Rozrost skilli i poleceń ograniczasz konsolidacją i właścicielami.
