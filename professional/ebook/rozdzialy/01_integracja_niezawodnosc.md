# Rozdział pierwszy. Integracja produkcyjna, niezawodność i ugruntowanie wiedzy

Ten rozdział odpowiada na pytanie: jak sprawić, żeby integracja z Claude działała niezawodnie przy dużym ruchu, przy awariach, przy migracjach i przy zmianach modelu. Omówimy cztery tematy. Wyszukiwanie w sieci z zaufanych źródeł. Wdrażanie przez CI CD, czyli ciągłą integrację i ciągłe dostarczanie. Niezawodność przy dużym wolumenie. I wreszcie wyszukiwanie wiedzy oraz migracje między modelami.

## Część pierwsza. Wykład

### Wyszukiwanie w sieci z zaufanych źródeł

Web search, czyli wyszukiwanie w sieci, jest w Claude narzędziem serwerowym. To znaczy, że nie musisz go sam wykonywać. Deklarujesz narzędzie w żądaniu, a Claude sam decyduje, kiedy szukać. Wyszukiwanie wykonuje się po stronie Anthropic, a wyniki wracają w tej samej odpowiedzi. Nie piszesz pętli, która uruchamia wyszukiwarkę i odsyła wyniki do modelu. Obok wyszukiwania jest narzędzie web fetch, czyli pobieranie strony. Pobiera ono pełną treść strony, ale tylko dla adresów, które już pojawiły się w rozmowie.

Najważniejszy parametr na egzaminie to allowed domains, czyli dozwolone domeny. To lista serwisów, z których wolno brać wyniki, na przykład dokumentacja producenta i strona regulatora. Filtr działa po stronie serwera. Wyniki z innych domen w ogóle nie trafiają do modelu, więc model nie może ich użyć, nawet gdyby użytkownik albo treść jakiejś strony próbowały go do tego namówić. Odwrotnym parametrem jest blocked domains, czyli zablokowane domeny. Używasz jednego albo drugiego, nigdy obu naraz, bo API odrzuci takie żądanie. Subdomeny są objęte automatycznie.

Drugi ważny parametr to max uses, czyli maksymalna liczba wyszukiwań w jednym żądaniu. Każde wyszukiwanie jest płatne osobno, a do tego wyniki zwiększają liczbę tokenów wejściowych. Max uses chroni więc koszt i zapobiega pętlom wyszukiwania.

Odpowiedzi oparte na wyszukiwaniu zawierają cytaty: adres, tytuł i przytoczony fragment. Pokazuj je użytkownikom i zapisuj w logach. W odpowiedziach regulowanych wymagaj, żeby każde twierdzenie miało cytat z dozwolonej domeny.

Teraz rzecz, która często pojawia się w pytaniach o debugowanie. Nieudane wyszukiwanie nie rzuca wyjątku. Odpowiedź ma status HTTP dwieście, czyli sukces, ale w miejscu wyników jest obiekt błędu, na przykład informacja, że przekroczono limit wyszukiwań. Kod musi sprawdzić typ zawartości, zanim zacznie czytać wyniki jak listę.

Jeszcze jeden sygnał: pause turn, czyli wstrzymana tura. Długa praca narzędzi serwerowych może się zatrzymać z takim powodem zakończenia. Wtedy odsyłasz rozmowę razem z wstrzymaną odpowiedzią asystenta, żeby Claude mógł kontynuować.

### Wdrażanie przez CI CD

Na poziomie Professional prompty traktujemy jak kod. Prompt systemowy, schematy narzędzi, identyfikator modelu, poziom wysiłku i konfiguracja agenta leżą w repozytorium, przechodzą przegląd jak każda zmiana w kodzie i są wdrażane tym samym potokiem. Zmiana promptu jest wdrożeniem. Ma swoją wersję, swój przegląd i swój rollback, czyli możliwość wycofania.

Identyfikator modelu przypinasz dokładnie. Wpisujesz konkretny model, a nie alias typu najnowszy. Dzięki temu zachowanie systemu nie zmienia się pod tobą bez twojej wiedzy. Aktualizacja modelu to świadoma, przejrzana zmiana.

Centralnym elementem jest bramka ewaluacyjna w CI. Każda zmiana, która dotyka promptów, narzędzi albo ustawień modelu, uruchamia zestaw ewaluacji. Jeśli wynik spadnie poniżej progu albo poniżej wyniku bazowego o więcej niż szum pomiarowy, scalenie albo wdrożenie jest zablokowane. Testy jednostkowe dla kodu deterministycznego, takiego jak parsery i obsługa narzędzi, uruchamiasz z zaślepionym API. Zachowanie modelu sprawdzają ewaluacje. Typowy układ to szybki zestaw przy każdej zmianie, pełny zestaw w nocy albo przed wydaniem, i twarde przypadki krytyczne, na przykład bezpieczeństwo albo zgodność z przepisami, gdzie jeden błąd zatrzymuje wydanie.

Sekrety w CI pochodzą z sejfu sekretów. Każde środowisko ma osobny klucz i osobny workspace, czyli obszar roboczy: osobno deweloperskie, testowe i produkcyjne. Dzięki temu koszty, limity i uprawnienia są rozdzielone. Tam, gdzie się da, zamiast długowiecznych kluczy używasz krótkotrwałych poświadczeń, na przykład federacji tożsamości obciążeń.

Wdrożenie odbywa się stopniowo. Najpierw ruch cieniowy, czyli shadow traffic: nowa wersja przetwarza kopie prawdziwych żądań, ale jej odpowiedzi nikt nie widzi. Potem canary, czyli wdrożenie kanarkowe: niewielki procent użytkowników dostaje nową wersję. Do tego flagi funkcji i szybki rollback. Na każdym etapie porównujesz jakość, opóźnienie, koszt i odsetek błędów obu wersji, zanim poszerzysz zasięg.

Agentów zarządzanych, czyli Managed Agents, też trzymasz jako kod. Definicje agentów i środowisk są plikami, a sesje przypinają się do konkretnej wersji agenta. Wydanie to nowa wersja, a wycofanie to wskazanie sesjom poprzedniej wersji.

### Niezawodność przy dużym wolumenie

Najpierw klasy błędów, bo egzamin uwielbia o nie pytać. Błąd czterysta dwadzieścia dziewięć to rate limit, czyli przekroczenie limitu szybkości. Czekasz tyle, ile mówi nagłówek retry after, i ponawiasz. Błąd pięćset dwadzieścia dziewięć oznacza przeciążenie, a błędy z serii pięćset to błędy serwera. Ponawiasz je z wykładniczym wycofaniem i jitterem, czyli losowym rozrzutem czasu oczekiwania. Błąd czterysta to złe żądanie. Nigdy go nie ponawiasz na ślepo, bo to samo żądanie zawsze da ten sam błąd. Trzeba je naprawić. Błędy czterysta jeden i czterysta trzy dotyczą poświadczeń i uprawnień. Tu też nie ponawiasz, tylko alarmujesz człowieka.

Jest tu ważna subtelność. Nie każdy błąd czterysta dwadzieścia dziewięć jest przejściowy. Jeśli organizacja wyczerpała limit wydatków, odpowiedź też ma kod czterysta dwadzieścia dziewięć, ale nie ma nagłówka retry after, a komunikat mówi o limicie wydatków. Taki błąd nie minie po kilku sekundach. Ponawianie go tylko marnuje czas. Trzeba przestać, powiadomić właściciela konta i wznowić po podniesieniu limitu.

Druga zasada: jedna warstwa ponowień. SDK, czyli oficjalna biblioteka, już ponawia błędy przejściowe, domyślnie dwa razy. Jeśli dodasz ponowienia we własnym kodzie, w kolejce i w bramce sieciowej, liczba prób się mnoży. Trzy warstwy po trzy próby to dwadzieścia siedem prób na jedno żądanie. Taka burza ponowień dobija przeciążony system. Wybierz jedną warstwę, która odpowiada za ponowienia, i ogranicz łączną liczbę prób.

Trzecia zasada: idempotencja. Narzędzia z efektami ubocznymi muszą być odporne na powtórzenie. Jeśli żądanie zostanie ponowione albo model wywoła to samo narzędzie drugi raz, klient nie może zostać obciążony dwa razy, a e-mail nie może wyjść dwa razy. Służy do tego klucz idempotencji albo sprawdzenie, czy operacja już została wykonana.

Czwarta zasada: bezpieczniki i tryb awaryjny. Gdy odsetek błędów gwałtownie rośnie, circuit breaker, czyli bezpiecznik, przestaje wysyłać żądania. System przechodzi w tryb zdegradowany: odpowiedź z pamięci podręcznej, prostszy model, zadanie odłożone do kolejki albo komunikat, żeby spróbować później. Potem stopniowo wraca do normalnej pracy. W systemach obsługujących wielu klientów budżet ponowień i stan bezpiecznika prowadzi się osobno dla każdego klienta. Wtedy problem jednego klienta nie odcina wszystkich pozostałych.

Piąta zasada: sprawdzaj powód zakończenia, zanim przeczytasz treść. Odmowa modelu, czyli refusal, przychodzi z kodem dwieście, a nie jako wyjątek. Odpowiedź ucięta przez limit tokenów też przychodzi z kodem dwieście. Kod, który traktuje każde dwieście jako sukces, pokaże użytkownikowi puste albo dziwne odpowiedzi. Dla odmów istnieje mechanizm fallbacks po stronie serwera, który ponawia odrzucone żądanie na innym modelu w ramach tego samego wywołania.

Szósta zasada dotyczy czasu. Długie odpowiedzi streamujesz, a biblioteki wręcz wymagają streamingu przy bardzo dużym limicie tokenów. Limity czasu ustawiasz świadomie. Pamiętaj, że timeout też jest ponawiany, więc łączny czas może wynieść limit czasu pomnożony przez liczbę prób.

Siódma zasada: nie wszystko musi być natychmiast. Pracę, która może poczekać, wysyłasz przez Message Batches API, czyli interfejs przetwarzania wsadowego. Jest mniej więcej o połowę tańszy. Wyniki wracają asynchronicznie i w dowolnej kolejności, więc łączysz je po identyfikatorze custom id, który sam nadajesz. Wyniki z błędem albo przeterminowane obsługujesz pojedynczo i ponawiasz tylko je, a nie całą paczkę. Wsady mają też osobną pulę limitów, więc nie zabierają przepustowości ruchowi na żywo.

Limity szybkości są liczone na organizację i na model. Osobno liczy się żądania na minutę, tokeny wejściowe na minutę i tokeny wyjściowe na minutę. Tokeny odczytane z bufora promptu zwykle nie liczą się do limitu tokenów wejściowych. Nagłe skoki ruchu wygładzasz limitem współbieżności po stronie klienta. Różne obciążenia możesz rozdzielić na osobne workspace'y z własnymi limitami.

### Wyszukiwanie wiedzy i migracje

Ugruntowanie odpowiedzi, czyli grounding, polega na tym, że model odpowiada na podstawie dostarczonych dokumentów, a nie z pamięci. Dokumenty wkładasz do promptu, w znacznikach albo jako bloki dokumentów. Polecasz modelowi odpowiadać tylko na ich podstawie i mówić wprost, gdy odpowiedzi w nich nie ma. Możesz włączyć funkcję Citations, czyli cytowania, która daje weryfikowalne cytaty z dokumentów. Uwaga na pułapkę: cytowania nie działają razem z ustrukturyzowanym formatem wyjścia. Takie połączenie kończy się błędem czterysta.

Kiedy system RAG, czyli generowanie wspomagane wyszukiwaniem, odpowiada źle, przyczyna najczęściej leży w wyszukiwaniu, a nie w generowaniu. Dlatego najpierw mierzysz wyszukiwanie osobno: czy właściwy fragment w ogóle znalazł się wśród zwróconych wyników. Ta miara to recall at k, czyli trafność wśród pierwszych k wyników. Dopiero gdy właściwy fragment był w kontekście, a odpowiedź dalej jest zła, zajmujesz się promptem albo modelem. Wyszukiwanie poprawiają wyszukiwanie hybrydowe, łączące wektory ze słowami kluczowymi, nagłówki kontekstowe dla fragmentów, reranking, czyli ponowne sortowanie wyników, oraz metadane z wersją i datą dokumentu.

Indeks starzeje się. Po zmianie źródła trzeba go przebudować. Dla faktów, które zmieniają się szybko, lepsze bywa wyszukiwanie w sieci ograniczone do zaufanych domen niż nieaktualny indeks.

Migracja na nowy model ma ustaloną kolejność. Czytasz notatki migracyjne i listę zmian łamiących zgodność. Na przykład na nowszych modelach niektóre parametry próbkowania zostały usunięte, prefill odpowiedzi zwraca błąd, a wymuszony wybór narzędzia też może zwracać błąd. Jeśli zmienił się tokenizer, ten sam tekst daje inną liczbę tokenów, więc przeliczasz koszty i limity funkcją count tokens. Ponownie stroisz poziom wysiłku, bo domyślne wartości różnią się między modelami. Uruchamiasz pełne ewaluacje. Potem ruch cieniowy, wdrożenie kanarkowe i pełne wdrożenie. Stary identyfikator modelu trzymasz w gotowości do wycofania.

Modele są wycofywane według harmonogramu. Wycofany identyfikator zwraca błędy, więc migrację planuje się przed datą wycofania, a nie po niej.

## Część druga. Pułapki

Pierwsza pułapka: dopisanie do promptu zdania, żeby model korzystał tylko z zaufanych stron. To prośba, a nie mechanizm. Narzędzie dalej zwraca wyniki z całego internetu. Poprawna odpowiedź to allowed domains.

Druga pułapka: lista zablokowanych domen zamiast listy dozwolonych. Nie da się wypisać wszystkich niezaufanych stron. Blocked domains pasuje do sytuacji, w której wolno szukać wszędzie poza kilkoma konkretnymi serwisami.

Trzecia pułapka: ponowienia na każdej warstwie dla pewności. To mnoży liczbę prób i pogłębia awarię.

Czwarta pułapka: ponawianie błędu czterysta, aż przejdzie. Nie przejdzie. Trzeba naprawić żądanie.

Piąta pułapka: ponawianie natychmiast, bez opóźnienia i bez jittera. Wszyscy klienci wracają w tej samej sekundzie i przeciążenie się utrzymuje.

Szósta pułapka: przełączenie całego ruchu na nowy model od razu, bo jest mocniejszy. Mocniejszy w ogólnych testach nie znaczy lepszy w twoim zadaniu. Brakuje ewaluacji, ruchu cieniowego i wdrożenia kanarkowego.

Siódma pułapka: alias zawsze wskazujący najnowszy model. Zachowanie zmienia się bez kontroli, a gdy pojawi się regresja, nie wiadomo, co ją spowodowało.

Ósma pułapka: szukanie przyczyny złych odpowiedzi RAG w temperaturze albo w modelu, zanim zmierzy się, czy wyszukiwanie w ogóle zwróciło właściwy fragment.

Dziewiąta pułapka: założenie, że wyniki wsadu wrócą w kolejności wysłania. Łączysz je po custom id.

Dziesiąta pułapka: jeden klucz API do wszystkich środowisk, zapisany w zmiennej repozytorium albo w kodzie.

Jak rozpoznać typ pytania. Słowa tylko, wyłącznie, zaufane źródła, regulator kierują do allowed domains. Słowa koszt i skala przy wyszukiwaniu kierują do max uses. Słowa weryfikowalność i audyt kierują do cytatów. Słowa zmiana promptu zepsuła produkcję albo zapobiec regresji kierują do bramki ewaluacyjnej w CI. Słowa nowy model, aktualizacja, wycofanie modelu kierują do przypiętego identyfikatora, ewaluacji, wdrożenia cieniowego i kanarkowego oraz rollbacku. Kody czterysta dwadzieścia dziewięć i pięćset dwadzieścia dziewięć oraz duplikaty akcji po ponowieniu kierują do retry after, wycofania z jitterem, jednej warstwy ponowień i idempotencji.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Nocne zadanie i limit wydatków

Firma tworząca treści marketingowe uruchamia w nocy duże zadanie generowania. Ostatniego dnia miesiąca, dziesięć minut po pierwszej, każde żądanie zaczyna zwracać błąd czterysta dwadzieścia dziewięć. Pętla z wykładniczym wycofaniem ponawia żądania do siódmej rano i nie osiąga ani jednego sukcesu. Zespół patrzy na zużycie i widzi, że liczba tokenów i żądań jest daleko poniżej opublikowanych limitów szybkości.

Kluczowe są szczegóły. Żadna odpowiedź nie miała nagłówka retry after, a komunikat błędu mówił o limicie wydatków organizacji. To nie jest chwilowe przeciążenie, tylko wyczerpany budżet, który nie odnowi się sam w ciągu minut. Właściwa zmiana to rozpoznawanie takiego błędu, natychmiastowe przerwanie ponowień, powiadomienie właściciela konta i wznowienie dopiero po podniesieniu albo zresetowaniu limitu.

Złe odpowiedzi w takim pytaniu zwykle proponują dłuższe wycofanie, więcej prób albo rozłożenie ruchu na więcej kluczy. Wszystkie one zakładają, że błąd jest przejściowy. Lekcja: nie każdy kod czterysta dwadzieścia dziewięć znaczy to samo. Czytaj nagłówki i treść błędu.

### Scenariusz drugi. Jeden klient wyłącza wszystkich

Platforma podpisów elektronicznych streszcza umowy dla trzystu organizacji. Wszystkie żądania idą przez jedną pulę workerów ze wspólnym budżetem ponowień i jednym bezpiecznikiem. Pewnego dnia jeden klient zaczyna wgrywać skany umów liczące dziewięćset stron. Te żądania kończą się błędem czterysta, bo prompt jest za długi. Klient HTTP mimo to je ponawia, aż wyczerpie wspólny budżet. Bezpiecznik się otwiera i na kwadrans odcina wszystkich trzystu klientów. Co ciekawe, ten sam bezpiecznik wcześniej dobrze chronił platformę przy przeciążeniach po stronie dostawcy.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsza poprawna zmiana: błędy złego żądania kończą się natychmiast, bez ponawiania, a ograniczone wycofanie dotyczy tylko błędów przejściowych, takich jak czterysta dwadzieścia dziewięć, pięćset dwadzieścia dziewięć i błędy serwera. Druga poprawna zmiana: budżet ponowień i stan bezpiecznika prowadzi się osobno dla każdego klienta, a osobny bezpiecznik dla całej usługi reaguje tylko na awarie po stronie dostawcy.

Zwróć uwagę na zdanie, że bezpiecznik dobrze się sprawdzał. Egzamin w ten sposób mówi ci, żeby go nie wyłączać. Złą odpowiedzią byłoby więc usunięcie bezpiecznika albo podniesienie wspólnego budżetu.

### Scenariusz trzeci. Trzy obciążenia w jednym workspace

Sklep internetowy wysyła przez jeden workspace trzy rodzaje ruchu. Asystent kupujących działa na żywo. Wzbogacanie katalogu ma wyniki potrzebne w ciągu trzydziestu sześciu godzin. Kontrole antyfraudowe przy kasie muszą wrócić w trzydzieści sekund. Podczas wyprzedaży asystent dostaje błędy limitu szybkości. Dane pokazują, że wzbogacanie katalogu zabiera około połowy tokenów wejściowych na minutę, a kontrole antyfraudowe przychodzą w kilkusekundowych falach, które na chwilę zabierają większość reszty.

Rozwiązanie wynika z dopasowania każdego obciążenia do jego wymagań czasowych. Wzbogacanie katalogu może czekać, więc idzie przez Message Batches API, które przetwarza pracę asynchronicznie i z osobną pulą limitów. Kontrole antyfraudowe nie mogą długo czekać, ale ich skoki są krótkie. Dostają więc własny workspace z własnym limitem, a nadmiar czeka w krótkiej kolejce, która rozładowuje falę w kilka sekund. Asystent na żywo przestaje walczyć o wspólną pulę.

Lekcja: zanim podniesiesz limity albo kupisz więcej przepustowości, zapytaj, które obciążenie naprawdę musi być natychmiastowe.

### Scenariusz czwarty. Prompt w monolicie

Asystent wyceny ubezpieczeń trzyma prompty w dużej aplikacji wdrażanej raz w miesiącu. Zmiana promptu dała zbyt ostrożne wyceny. Jej wycofanie przy okazji cofnęło niezwiązaną poprawkę w rozliczeniach, bo obie zmiany były w tym samym wdrożeniu. Regulator wymaga teraz wykazania, które instrukcje dały każdą wycenę, a zespół chce móc wydać albo wycofać prompt w ciągu doby.

Właściwa zmiana: prompty stają się wersjonowanymi artefaktami, wydawanymi niezależnie od aplikacji, z wycofaniem jednym krokiem. Przy każdej wycenie zapisuje się wersję promptu, która ją wytworzyła. To jednocześnie rozwiązuje problem szybkości wydań i wymóg regulatora.

## Część czwarta. Powtórka

Zapamiętaj z tego rozdziału kilka zdań.

Zaufane źródła w wyszukiwaniu to allowed domains, filtr po stronie serwera, a nie prośba w prompcie. Max uses kontroluje koszt wyszukiwania. Cytaty dają weryfikowalność.

Prompty, narzędzia i konfiguracja modelu są wersjonowane jak kod. Każda ich zmiana przechodzi przez bramkę ewaluacyjną w CI, która blokuje wdrożenie przy spadku wyniku poniżej bazowego.

Identyfikator modelu przypinasz dokładnie. Migracja to notatki migracyjne, przeliczenie tokenów, ponowne strojenie wysiłku, pełne ewaluacje, ruch cieniowy, wdrożenie kanarkowe i gotowy rollback.

Ponawiasz tylko błędy przejściowe, z retry after, wykładniczym wycofaniem i jitterem, w jednej warstwie. Błędów złego żądania i błędów uprawnień nie ponawiasz. Limit wydatków to nie limit szybkości.

Narzędzia z efektami ubocznymi są idempotentne. Bezpieczniki i budżety ponowień rozdzielasz per klient, gdy system obsługuje wielu klientów.

Kod dwieście to nie zawsze sukces. Zawsze sprawdzasz powód zakończenia.

Złe odpowiedzi RAG diagnozujesz od wyszukiwania. Pracę, która może poczekać, wysyłasz wsadem i łączysz wyniki po custom id.
