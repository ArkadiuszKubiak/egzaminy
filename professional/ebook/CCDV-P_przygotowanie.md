# Claude Certified Developer – Professional. Przygotowanie do egzaminu

# Wstęp. Jak korzystać z tej książki

Ta książka przygotowuje do egzaminu Claude Certified Developer, poziom Professional, w skrócie CCDV-P. Została napisana tak, żeby dało się jej słuchać, na przykład w samochodzie, na spacerze albo przed snem. Dlatego nie ma w niej tabel, fragmentów kodu ani skrótów, które lektor musiałby literować. Wszystko, co ważne, jest powiedziane pełnymi zdaniami.

Egzamin jest po angielsku, a ta książka jest po polsku. Kluczowe terminy zostawiam jednak w oryginale i od razu je tłumaczę. Na przykład: prompt caching, czyli buforowanie promptu. Albo: rate limit, czyli limit szybkości. Dzięki temu na egzaminie rozpoznasz te słowa od razu, bez tłumaczenia w głowie.

## Jak wygląda egzamin

Egzamin Professional sprawdza, czy umiesz budować i utrzymywać systemy z Claude w produkcji. Nie chodzi już o podstawy, takie jak to, czym jest token albo jak napisać dobry prompt. Chodzi o to, co się dzieje, kiedy system obsługuje tysiące żądań dziennie, kiedy coś się psuje o trzeciej w nocy, kiedy rachunek rośnie szybciej niż ruch, i kiedy dwudziestu programistów używa agentów w tym samym repozytorium.

Pełny test próbny, zgodny z przewodnikiem egzaminacyjnym w wersji pierwszej, ma siedemdziesiąt pytań i sto dwadzieścia minut. Daje to mniej więcej półtorej minuty na pytanie, z niewielkim zapasem. Około czternastu pytań to pytania typu select two, czyli zaznacz dwie odpowiedzi. Takie pytanie daje punkt tylko wtedy, gdy obie zaznaczone odpowiedzi są poprawne. Oficjalny próg zaliczenia nie jest znany. Bezpiecznie jest celować w co najmniej trzy czwarte poprawnych odpowiedzi.

Pytania są długie. Każde to scenariusz z konkretnej firmy: bank, ubezpieczyciel, sklep internetowy, zespół platformowy. W scenariuszu są liczby, ograniczenia i zwykle opis tego, co już próbowano i co nie zadziałało. Potem pada pytanie: która zmiana najlepiej rozwiąże problem. Cztery odpowiedzi brzmią rozsądnie. Różnica między dobrą a złą odpowiedzią jest często subtelna.

## Osiem domen egzaminu

Egzamin obejmuje osiem obszarów. Każdemu odpowiada jeden rozdział tej książki.

Pierwszy obszar to integracja produkcyjna, niezawodność i ugruntowanie wiedzy. Mówimy tam o wyszukiwaniu w sieci z zaufanych źródeł, o wdrażaniu przez potoki CI CD, o ponawianiu błędów i o migracji na nowe modele.

Drugi obszar to zaawansowana architektura agentów i orkiestracja. Kiedy jeden agent wystarczy, a kiedy potrzeba wielu. Jak dzielić pracę między agentów, jak zarządzać kontekstem w długich zadaniach i jak działają agenci zarządzani przez Anthropic.

Trzeci obszar to obserwowalność i monitoring produkcyjny. Co logować, jak śledzić przebieg żądania krok po kroku, jakie metryki obserwować i jak rozpoznać, że jakość po cichu spada.

Czwarty obszar to inżynieria ewaluacji i zapewnianie jakości. Jak budować zestawy testowe, jak oceniać odpowiedzi automatycznie, jak używać modelu jako sędziego i jak blokować wdrożenie, które pogarsza wyniki.

Piąty obszar to zabezpieczenia w czasie działania i bezpieczeństwo produkcyjne. Wstrzykiwanie poleceń, uprawnienia narzędzi, piaskownice, sekrety i zasada najmniejszych uprawnień.

Szósty obszar to zaawansowane debugowanie i reagowanie na incydenty. Jak czytać ślady działania agenta, jak znaleźć prawdziwą przyczynę błędu i jak przeprowadzić incydent od wykrycia do wniosków.

Siódmy obszar to operacje na flocie agentów w dostarczaniu oprogramowania. Claude Code w zespołach, ustawienia zarządzane centralnie, hooki, serwery MCP, agenci w CI i zasady pracy wielu sesji naraz.

Ósmy obszar to optymalizacja kosztu i opóźnień w skali. Wybór modelu, poziom wysiłku, buforowanie promptu, przetwarzanie wsadowe i streaming.

## Jak zbudowany jest każdy rozdział

Każdy rozdział ma cztery części. Najpierw wykład, czyli spokojne omówienie materiału. Potem pułapki, czyli typowe złe odpowiedzi, które egzamin podsuwa, i sposób, żeby je rozpoznać. Następnie scenariusze. To historie oparte na pytaniach z banku, opowiedziane tak, jak opowiada się przypadek na szkoleniu: sytuacja, co poszło źle, jaka decyzja jest właściwa i dlaczego. Na końcu powtórka, czyli kilka zdań do zapamiętania.

Najlepiej słuchać jednego rozdziału na raz, a potem od razu zrobić kilka pytań z tej samej domeny w aplikacji do nauki. Słuchanie buduje zrozumienie, a pytania sprawdzają, czy umiesz je zastosować pod presją.

## Jedna zasada, która wraca w całej książce

Zanim zaczniemy, zapamiętaj jedną myśl, bo będzie wracać w prawie każdym rozdziale. Na tym egzaminie mechanizm wygrywa z prośbą. Jeśli coś musi być zawsze prawdą, na przykład agent nie może usuwać plików, odpowiedź musi bazować na wyszukiwaniu tylko z zaufanych stron albo wydatki nie mogą przekroczyć budżetu, to poprawna odpowiedź prawie zawsze egzekwuje to w kodzie, w konfiguracji albo w uprawnieniach. Zła odpowiedź prosi o to model w prompcie albo prosi ludzi, żeby pamiętali. Prośba jest dobra do kształtowania stylu i zachowania. Do gwarancji potrzebny jest mechanizm.

Druga myśl brzmi tak: decyzje opieraj na pomiarze. Zanim zmienisz model, prompt albo architekturę, sprawdź, gdzie naprawdę leży problem. Egzamin często podsuwa odpowiedź, która wygląda na zdecydowane działanie, ale zgaduje przyczynę. Lepsza odpowiedź najpierw mierzy.

Zaczynamy.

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

# Rozdział drugi. Zaawansowana architektura agentów i orkiestracja

To najobszerniejsza domena w ścieżce Professional, więc na egzaminie należy spodziewać się wielu pytań z tego obszaru. Rozdział odpowiada na pytanie: jak projektować systemy agentowe, które są trwałe, przewidywalne i rozwijają się na podstawie dowodów z produkcji, a nie przeczucia. Omówimy subagentów, mechanikę narzędzi, agentów zarządzanych, zarządzanie kontekstem, skille i pluginy.

## Część pierwsza. Wykład

### Najpierw najprostsze rozwiązanie

Zanim przejdziemy do subagentów, jedna zasada, która rozstrzyga wiele pytań. Są trzy poziomy złożoności. Pojedyncze wywołanie modelu. Workflow, czyli przepływ pracy sterowany kodem, w którym kod wywołuje model krok po kroku w ustalonej kolejności. I agent, czyli model, który sam wybiera kolejne kroki i narzędzia w pętli.

Workflow pasuje do zadań, których kroki są znane z góry. Agent pasuje do zadań otwartych, w których nie da się z góry przewidzieć ścieżki. Jeśli proces ma ustaloną kolejność, na przykład wynikającą z polityki albo przepisów, to agent, który sam planuje kolejne kroki, dodaje tylko koszt i zmienność. Złożoność dodajesz wtedy, gdy ślady działania i ewaluacje pokazują konkretne wąskie gardło: przepełniony kontekst, za długi czas albo potrzebę specjalizacji. Nie dodajesz jej na zapas, żeby system był skalowalny.

### Subagenci

Subagent to osobna instancja Claude z własnym oknem kontekstu, własnym promptem systemowym, ograniczonym zestawem narzędzi i opcjonalnie własnym modelem. Rodzic, czyli orkiestrator, deleguje zadanie. Subagent pracuje w izolacji i zwraca tylko skondensowany wynik. W Claude Code subagentów definiuje się jako pliki Markdown z nagłówkiem zawierającym nazwę, opis, listę narzędzi i model, a pod nagłówkiem jest prompt systemowy. Pliki leżą w katalogu agentów projektu albo użytkownika.

Po co są subagenci. Po pierwsze izolacja kontekstu. Przeglądanie dziesiątek plików, czytanie logów czy wyszukiwanie odbywa się w kontekście subagenta, a główna rozmowa zostaje czysta. Rodzic widzi wniosek, a nie zrzuty plików. Po drugie równoległość. Niezależne zadania biegną jednocześnie, co skraca czas. Po trzecie specjalizacja. Każda rola ma skupiony prompt i minimalne narzędzia, na przykład recenzent tylko do odczytu. Po czwarte koszt. Do zadań polegających głównie na czytaniu można użyć tańszego modelu.

Subagenci mają też koszty. Każdy startuje na zimno i musi od nowa zbudować kontekst, który rodzic już ma. Systemy wieloagentowe zużywają łącznie kilka razy więcej tokenów niż pojedynczy agent. Koordynacja wprowadza nowe sposoby awarii: zdublowaną pracę, sprzeczne edycje i szczegóły zgubione w podsumowaniach.

Dobry subagent ma cztery cechy. Pierwsza: opis, który mówi, kiedy go użyć, a czasem także kiedy go nie używać. To na podstawie opisu model decyduje o automatycznym delegowaniu. Opis w stylu pomocny recenzent nie mówi nic, więc model prawie nigdy go nie wybierze. Druga: minimalne narzędzia. Recenzent kodu dostaje czytanie i wyszukiwanie, a nie edycję i powłokę. Trzecia: kontrakt wyjścia. Subagent wie, co ma zwrócić, w jakim formacie i jak długo, z jakimi dowodami, na przykład ze ścieżkami plików i numerami linii. Czwarta: samowystarczalny brief przy wywołaniu. Subagent nie widzi rozmowy rodzica, więc wiadomość z zadaniem musi zawierać cel, potrzebny kontekst, ograniczenia, definicję ukończenia i oczekiwany format. Brief w stylu kontynuuj zadanie jest bezużyteczny. Z drugiej strony brief nie powinien być całą historią rozmowy, bo wtedy subagent wciąga do oceny rzeczy, które do zadania nie należą.

Kiedy używać subagentów. Do pracy szerokiej, dającej się zrównoleglić, polegającej głównie na czytaniu albo łatwej do odizolowania. Kiedy ich unikać. Przy małych zadaniach, które rodzic zrobi w kilku wywołaniach narzędzi. Przy ściśle powiązanych, sekwencyjnych edycjach tych samych plików. I wtedy, gdy rodzic i tak potrzebuje surowych szczegółów.

Typowe wzorce orkiestracji to orkiestrator i wykonawcy, gdzie lider planuje, wykonawcy realizują, a lider łączy wyniki. Dalej rozgałęzienie i scalenie, czyli równoległe badanie i połączenie wniosków. Potok, w którym wynik jednego etapu zasila następny. I subagent weryfikujący, który niezależnie sprawdza pracę głównego agenta. Hierarchie trzymaj płytkie, a wyniki zwięzłe.

### Mechanika narzędzi

Narzędzie definiujesz nazwą, opisem i schematem wejścia w formacie JSON Schema. Gdy Claude chce użyć narzędzia, zwraca blok tool use, a powód zakończenia brzmi tool use. Twój kod wykonuje narzędzie i w następnej wiadomości użytkownika odsyła blok tool result z tym samym identyfikatorem. Pętla trwa, aż model zakończy turę.

Dwie zasady, o które egzamin lubi pytać. Jeśli model wywołał kilka narzędzi równolegle, wszystkie wyniki odsyłasz w jednej wiadomości. Jeśli narzędzie zawiodło, nie pomijasz go. Odsyłasz wynik oznaczony jako błąd, z opisem, co się stało. Gdy pominiesz nieudane wywołanie, model nie wie, co zaszło, i zaczyna zgadywać albo ponawiać.

Opcja strict, czyli tryb ścisły, gwarantuje, że wejście narzędzia jest zgodne ze schematem. Na najnowszych modelach wymuszony wybór narzędzia, czyli tool choice ustawiony na dowolne albo konkretne narzędzie, zwraca błąd. Model prowadzi się więc dobrym opisem i instrukcją albo używa ustrukturyzowanego wyjścia. Wejścia narzędzi zawsze parsujesz jako JSON, nigdy przez dopasowywanie tekstu.

Narzędzia klienckie wykonuje twój kod. Narzędzia serwerowe, takie jak wyszukiwanie w sieci, pobieranie stron czy wykonywanie kodu, działają na infrastrukturze Anthropic. Tool Runner w SDK automatyzuje pętlę dla twoich narzędzi. Ręczna pętla jest lepsza, gdy potrzebujesz akceptacji, własnego logowania albo warunkowego wykonania.

Gdy narzędzi jest bardzo dużo, ich definicje zapychają kontekst. Wtedy używasz tool search, czyli wyszukiwania narzędzi: rzadko używane narzędzia oznaczasz do odroczonego ładowania, a model wyszukuje je, gdy są potrzebne. Programowe wywoływanie narzędzi pozwala z kolei Claude wywoływać narzędzia z kodu i trzymać wyniki pośrednie poza kontekstem.

### Agenci zarządzani

Managed Agents to agenci hostowani przez Anthropic. Anthropic uruchamia pętlę agenta i osobny kontener piaskownicy dla każdej sesji, z powłoką, operacjami na plikach i wykonywaniem kodu. Raz tworzysz trwałego, wersjonowanego agenta z modelem, promptem, narzędziami, skillami i serwerami MCP. Potem uruchamiasz sesje, które się do niego odwołują. Sesja strumieniuje zdarzenia, a ty wysyłasz wiadomości użytkownika i wyniki własnych narzędzi.

Ważna zasada: agenta nie tworzy się przy każdym żądaniu. Tworzy się go raz, jako wersjonowaną definicję, najlepiej z pliku w repozytorium. Tworzenie agenta w ścieżce żądania to błąd, który egzamin podsuwa jako jedną z odpowiedzi.

Mechanizmy kontroli w agentach zarządzanych są ważne na egzaminie. Polityki uprawnień dla każdego narzędzia: zawsze zezwalaj, zawsze pytaj albo automatycznie. Sieć środowiska w trybie ograniczonym, z listą dozwolonych hostów. Vault, czyli sejf poświadczeń: sekret jest podstawiany dopiero przy wyjściu ruchu na zewnątrz, a piaskownica widzi tylko znacznik zastępczy. Model nigdy nie widzi prawdziwego sekretu. Budżety sesji, czyli twarde limity kosztu. Magazyny pamięci. Zaplanowane uruchomienia sterowane harmonogramem. Ocena wyników, w której oceniający iteruje agenta względem rubryki. I przepływy wieloagentowe z liderem i tańszymi wykonawcami.

Kiedy wybrać agentów zarządzanych, a kiedy własną pętlę. Agenci zarządzani są domyślnym wyborem, gdy nie chcesz sam utrzymywać pętli i piaskownicy, zwłaszcza przy małym zespole i długich zadaniach. Własną pętlę na Messages API albo w Agent SDK wybierasz, gdy musisz uruchamiać obliczenia na własnej infrastrukturze, potrzebujesz wymogów takich jak brak przechowywania danych albo zgodność medyczna, albo pracujesz na platformie, gdzie agenci zarządzani nie są dostępni.

### Zarządzanie kontekstem

Kontekst to budżet. Prompt systemowy, definicje narzędzi, historia, wyniki narzędzi i myślenie dzielą to samo okno. Więcej kontekstu oznacza większy koszt, większe opóźnienie i rozmytą uwagę modelu. To zjawisko nazywa się context rot, czyli psucie się kontekstu. Długie pętle agentowe bardzo szybko gromadzą wyniki narzędzi.

Każda tura wysyła całą historię od nowa, więc koszt wejścia rośnie z każdą turą. Prompt caching, czyli buforowanie promptu, sprawia, że stały prefiks jest tani, bo odczyt z bufora kosztuje około jednej dziesiątej zwykłej ceny. Jednak każda zmiana na początku kontekstu unieważnia bufor od tego miejsca. Dlatego dynamiczne dane, takie jak aktualny czas czy identyfikator żądania, nie powinny stać na początku promptu systemowego.

Techniki zarządzania kontekstem są następujące. Wyniki narzędzi mają być krótkie i treściwe: paginowane, przefiltrowane, przycięte z notatką, że coś pominięto. Stare wyniki narzędzi usuwasz mechanizmem context editing, czyli edycji kontekstu. Historię streszczasz kompakcją po stronie serwera albo poleceniem kompakcji w Claude Code. Trwałe ustalenia zapisujesz poza kontekstem, w plikach notatek, w pamięci albo w liście zadań, i wczytujesz je ponownie, gdy są potrzebne. Eksplorację wysyłasz do subagentów. Zamiast ładować wszystkie definicje narzędzi, używasz wyszukiwania narzędzi.

Czyszczenie i kompakcja mają swój koszt, bo zmieniają prefiks i tracą trafienia w buforze. Stosuje się je wtedy, gdy zysk z mniejszego promptu jest większy. Po kompakcji warto przypomnieć modelowi cel.

W długich zadaniach, które mogą zostać przerwane, sama rozmowa nie jest wiarygodnym zapisem postępu. Postęp trzymasz w zewnętrznym rejestrze, do którego zapisujesz stan przed każdym efektem ubocznym i po nim. Wznowiony przebieg czyta rejestr i uzgadnia go z faktycznym stanem systemu źródłowego.

### Skille

Skill to katalog z plikiem SKILL, który ma nagłówek z nazwą i opisem, a pod nim instrukcje. Do tego opcjonalne skrypty, szablony i pliki referencyjne. Skille działają na zasadzie progressive disclosure, czyli stopniowego ujawniania. Na starcie model widzi tylko nazwę i opis. Treść wczytuje dopiero wtedy, gdy skill pasuje do zadania, a dołączone pliki dopiero wtedy, gdy są potrzebne. Dzięki temu wiele skilli kosztuje bardzo mało kontekstu.

Opis jest wyzwalaczem. Musi mówić, co skill robi i kiedy go użyć, najlepiej z konkretnymi frazami i typami plików. Niejasny opis oznacza, że skill nigdy się nie uruchomi albo uruchomi się przy złych zadaniach.

Skille zapisują wiedzę instytucjonalną, czyli to, jak twoja organizacja robi różne rzeczy: listę kontrolną wydania, zasady marki, procedurę incydentu, konwencje danych, osobliwości wewnętrznego API. Zapisujesz to raz, wersjonujesz, przeglądasz, a każdy agent i każda osoba może z tego korzystać. Kroki deterministyczne umieszczasz w dołączonych skryptach, a nie w opisie słownym.

Skille można trzymać osobiście u użytkownika, w projekcie w repozytorium, w pluginach dystrybuowanych przez marketplace albo udostępniać przez Skills API dla Claude API i agentów zarządzanych. Wspólne skille potrzebują właściciela, wersjonowania i przeglądu zmian, tak jak kod.

Walidacja skilla przed dystrybucją obejmuje cztery rzeczy. Poprawną strukturę, czyli prawidłowy nagłówek z nazwą i opisem oraz istnienie plików, do których skill się odwołuje. Testy wyzwalania: prośby, które powinny go uruchomić, i prośby, które nie powinny. Ewaluacje wyników na reprezentatywnych zadaniach. I bezpieczeństwo skryptów: żadnych sekretów, minimalne uprawnienia. Po zmianie modelu walidację powtarzasz.

Częsta zła odpowiedź na egzaminie brzmi: wklej cały proces do pliku CLAUDE. Taki plik jest wczytywany w każdej sesji, więc zajmuje kontekst nawet wtedy, gdy proces nie jest potrzebny. Skill ładuje się tylko wtedy, gdy pasuje.

### Pluginy

Plugin to paczka dla Claude Code, która może zawierać skille, polecenia, subagentów, hooki i konfiguracje serwerów MCP, opisana manifestem. Pluginy instaluje się z marketplace'ów, czyli repozytoriów z manifestem marketplace. Jedna instalacja daje całemu zespołowi spójny zestaw: te same skille, tych samych recenzentów, te same hooki i serwery MCP. Aktualizacje wersji trafiają do wszystkich.

Zarządzanie pluginami należy do administratorów. Ustawienia zarządzane centralnie ograniczają, które marketplace'y i pluginy są dozwolone. Hooki i serwery MCP z pluginów przechodzą przegląd przed zatwierdzeniem, bo uruchamiają kod z uprawnieniami użytkownika i mają dostęp do danych. Wersje się przypina i waliduje przed publikacją.

## Część druga. Pułapki

Pierwsza pułapka: więcej agentów znaczy lepiej. Mnożą się tokeny, sposoby awarii i trudność debugowania. Często wystarczy lepszy kontekst, lepsze narzędzie albo zwykły workflow.

Druga pułapka: większe okno kontekstu jako lekarstwo na przepełniony kontekst. Dłuższy kontekst dalej się psuje i kosztuje w każdej turze.

Trzecia pułapka: subagent do każdego małego kroku. Narzut zimnego startu i podsumowania przewyższa zysk.

Czwarta pułapka: kilku subagentów równolegle edytujących te same, ściśle powiązane pliki. Przyjmują sprzeczne założenia, a uzgadnianie ich zmian zjada cały zysk.

Piąta pułapka: subagent z pełnymi uprawnieniami na wszelki wypadek.

Szósta pułapka: brief kontynuuj zadanie albo przekazanie subagentowi całej historii rozmowy.

Siódma pułapka: ogólnikowy opis skilla albo subagenta. Nie wyzwala się albo wyzwala przy złych zadaniach.

Ósma pułapka: tworzenie agenta zarządzanego przy każdym żądaniu zamiast raz, z wersjonowaniem.

Dziewiąta pułapka: sekrety w prompcie systemowym zamiast w vault.

Dziesiąta pułapka: pominięcie nieudanego wywołania narzędzia zamiast odesłania wyniku z błędem.

Jedenasta pułapka: dynamiczne dane na początku promptu, które rozbijają bufor.

Jak rozpoznać typ pytania. Dużo niezależnych źródeł, przepełniony kontekst, praca równoległa kierują do subagentów. Mała zmiana, kroki zależne od siebie, te same pliki kierują do jednego agenta. Ustalona kolejność kroków kieruje do workflow. Subagent nie jest wywoływany kieruje do opisu. Subagent robi za dużo kieruje do narzędzi. Wyniki subagenta są bezużyteczne kieruje do kontraktu wyjścia i briefu. Koszt rośnie z każdą turą i jakość spada po wielu wywołaniach kieruje do higieny kontekstu. Długie zadania, piaskownica, brak własnej infrastruktury, sekrety kierują do agentów zarządzanych z vault. Powtarzalny proces i wiedza zespołu kierują do skilla. Dystrybucja do wielu programistów kieruje do pluginu w firmowym marketplace.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Autonomiczny agent w szpitalu

Sieć szpitali używa autonomicznego agenta do sprawdzania wypisów. Agent potwierdza obecność uzgodnienia leków, listy alergii, wizyt kontrolnych i instrukcji dla pacjenta, a potem porównuje kluczowe pola z dokumentacją medyczną. Polityka kliniczna wymaga tych samych kontroli w tej samej kolejności dla każdego pacjenta. Ślady działania pokazują, że agent wykonuje kontrole poprawnie, ale za każdym razem w innej kolejności, a około sześćdziesięciu procent jego tokenów idzie na decydowanie, którą kontrolę zrobić następną.

Poprawna odpowiedź: kod aplikacji wywołuje Claude dla każdej kontroli w wymaganej kolejności i waliduje wynik każdego kroku przed przejściem dalej. To klasyczny workflow. Kroki i kolejność są znane z góry, więc planowanie przez agenta nic nie wnosi, a kosztuje i wprowadza zmienność. Złe odpowiedzi proponują zwykle dopisanie kolejności do promptu agenta albo dodanie subagenta nadzorującego. Oba pomysły zostawiają planowanie tam, gdzie nie jest potrzebne.

### Scenariusz drugi. Pięciu subagentów i jeden interfejs

Zespół fintech chce zmienić wspólny interfejs płatności i jego dwunastu ściśle powiązanych wywołujących. Planuje uruchomić pięciu równoległych subagentów, z których każdy edytuje część plików. W pilocie subagenci przyjęli sprzeczne założenia co do nowego interfejsu, a agent główny spędził wiele tur na godzeniu ich zmian, które i tak nie przeszły sprawdzania typów. Koszt tokenów jest dla zespołu ważny.

Poprawna odpowiedź: jeden agent, który robi powiązane zmiany po kolei. Układy wieloagentowe opłacają się przy szerokiej, niezależnej pracy. Tutaj każda edycja zależy od wspólnych decyzji. Równolegli wykonawcy się rozjeżdżają, a uzgadnianie zjada zysk. Jeden agent utrzymuje spójny obraz interfejsu i zużywa kilka razy mniej tokenów.

### Scenariusz trzeci. Wznawianie migracji

Agent przez kilka dni migruje trzysta dashboardów do nowego narzędzia analitycznego i dla każdego tworzy zgłoszenie migracji. Gdy przebieg zostanie przerwany, wznowiony przebieg czyta swoją wcześniejszą rozmowę i stan narzędzia, żeby zdecydować, gdzie kontynuować. Po czterech przerwach jedenaście dashboardów ma po dwa zgłoszenia, a siedem nie ma żadnego.

Poprawna odpowiedź: zewnętrzny rejestr, w którym agent oznacza każdy dashboard przed utworzeniem zgłoszenia i po nim. Przy wznowieniu wpisy przerwane w połowie są uzgadniane z faktycznym stanem zgłoszeń. Rozmowa nie jest wiarygodnym zapisem pracy w toku, a wnioskowanie o postępie prowadzi do duplikatów i luk. Rejestr zapisywany wokół każdego efektu ubocznego mówi dokładnie, co jest gotowe, co nietknięte, a co przerwane.

### Scenariusz czwarty. Subagent, który wie za dużo

Asystent onboardingu w platformie kadrowej rozmawia z nowymi pracownikami, a potem deleguje przegląd dokumentów do weryfikacji przeszłości subagentowi. Jako zadanie przekazuje mu całą historię rozmowy. W siedmiu procentach raportów subagent cytuje uwagi z niezwiązanej negocjacji wynagrodzenia jako ryzyko w dokumentach. Prompt systemowy subagenta już mówi, żeby oceniał tylko dokumenty.

Poprawna odpowiedź: wąski brief z identyfikatorami dokumentów, zakresem oceny i oczekiwanym formatem wyniku, bez historii rozmowy. Kolejna instrukcja w prompcie nie pomoże, bo problemem jest to, co trafia do kontekstu. Subagent ocenia to, co widzi. Jeśli nie powinien czegoś brać pod uwagę, nie powinien tego dostać.

## Część czwarta. Powtórka

Zaczynasz od najprostszego rozwiązania. Ustalone kroki to workflow. Agent jest do zadań otwartych. Złożoność dodajesz na podstawie śladów działania i ewaluacji.

Subagenci dają izolację kontekstu, równoległość, specjalizację i tańszy model do czytania. Kosztują kilka razy więcej tokenów i dodają koordynację. Nie używasz ich do ściśle powiązanych edycji tych samych plików.

Dobry subagent ma opis mówiący, kiedy go użyć, minimalne narzędzia, kontrakt wyjścia i samowystarczalny, wąski brief.

W pętli narzędzi wszystkie wyniki równoległych wywołań odsyłasz w jednej wiadomości, a błąd narzędzia odsyłasz jako wynik z błędem.

Agenta zarządzanego tworzysz raz i wersjonujesz. Sekrety trzymasz w vault. Uprawnienia ustawiasz politykami, a koszt ograniczasz budżetem sesji.

Kontekst to budżet. Przycinasz wyniki narzędzi, czyścisz stare, kompaktujesz historię, trwałe ustalenia trzymasz w plikach, a dynamiczne dane nie stoją na początku promptu. Postęp długich zadań zapisujesz w zewnętrznym rejestrze.

Skill to wiedza instytucjonalna ładowana tylko wtedy, gdy pasuje. Opis jest wyzwalaczem. Plugin to sposób dystrybucji dla całego zespołu, pod kontrolą ustawień zarządzanych.

# Rozdział trzeci. Obserwowalność i monitoring produkcyjny

Ten rozdział odpowiada na pytanie: skąd wiesz, że system z Claude działa dobrze, i jak szybko dowiesz się, że przestał. Omówimy, co da się zmierzyć, jak zamienić metryki w decyzje i jak panować nad wydatkami.

## Część pierwsza. Wykład

### Co da się zmierzyć przy każdym żądaniu

Każda odpowiedź Claude API zawiera pole usage, czyli zużycie. Są w nim tokeny wejściowe, tokeny wyjściowe, tokeny zapisane do bufora promptu i tokeny odczytane z bufora. Jest też zużycie narzędzi serwerowych, na przykład liczba wyszukiwań w sieci. Odpowiedź zawiera powód zakończenia, czyli stop reason. Może to być normalne zakończenie tury, ucięcie przez limit tokenów, wywołanie narzędzia, wstrzymanie tury albo odmowa. Przy odmowach są dodatkowe szczegóły. Każda odpowiedź ma też identyfikator żądania, który pozwala znaleźć konkretne wywołanie, także w kontakcie ze wsparciem Anthropic. Jeśli używasz mechanizmu fallbacks, odpowiedź mówi, który model faktycznie obsłużył żądanie.

Z tego budujesz metryki pochodne. Opóźnienie, zarówno czas do pierwszego tokenu, jak i czas całkowity, w percentylach: medianę, dziewięćdziesiąty piąty i dziewięćdziesiąty dziewiąty. Tokeny i koszt na żądanie, ale przede wszystkim na ukończone zadanie. Odsetek trafień w bufor, czyli odczyty z bufora podzielone przez wszystkie tokeny wejściowe. Odsetek błędów w podziale na klasy. Odsetek odmów. Odsetek odpowiedzi uciętych przez limit tokenów. Liczbę wywołań narzędzi i odsetek błędów narzędzi na przebieg. Liczbę tur na zadanie. Liczbę ponowień na żądanie.

Pamiętaj o rzeczy, która wraca w wielu pytaniach. Odpowiedzi ucięte i odmowy mają kod HTTP dwieście. Monitoring, który patrzy tylko na błędy serwera, ich nie zobaczy.

### Sygnały jakości

Metryki techniczne nie mówią, czy odpowiedzi są dobre. Do tego potrzebujesz sygnałów jakości. Pierwszy to ewaluacje online, czyli ocena próbki ruchu produkcyjnego: sprawdzenia w kodzie i model w roli sędziego z rubryką. Drugi to opinie użytkowników: oceny, poprawki, które wprowadzają do odpowiedzi, i eskalacje do człowieka. Trzeci to sukces zadania w świecie biznesowym: rozwiązane zgłoszenie, scalona zmiana w kodzie, zaakceptowana sugestia.

### Śledzenie agentów

Dla agentów podstawowym narzędziem jest trace, czyli ślad. Jeden ślad obejmuje całe zadanie. W środku są spany, czyli odcinki, po jednym na każde wywołanie modelu i każde wywołanie narzędzia, z wejściem, wyjściem, czasem, liczbą tokenów i powodem zakończenia. Biblioteki integrują się ze standardem OpenTelemetry, a sesje agentów zarządzanych można oglądać w przeglądarce sesji w konsoli. Ślady zamieniają ogólnik agent się pomylił na konkretną informację: krok siódmy dostał pusty wynik narzędzia. Logowanie tylko wyniku końcowego nie pozwala znaleźć pierwszego kroku, który zawiódł.

Ślady kosztują, więc się je próbkuje. Ważna subtelność: próbkowanie na początku żądania, tak zwane head based, decyduje, zanim wiadomo, czy żądanie się powiedzie. Gdy przy stałym budżecie ruch rośnie, odsetek próbkowania spada dokładnie wtedy, gdy przybywa awarii. Próbkowanie na końcu, tail based, decyduje po zakończeniu śladu. Może więc zachować wszystkie ślady z błędami i przekroczeniem czasu, a resztę budżetu przeznaczyć na niewielką próbkę udanych przebiegów do porównań.

### Telemetria Claude Code

Claude Code potrafi eksportować metryki i zdarzenia w standardzie OpenTelemetry. Włącza się to zmienną środowiskową i standardowymi zmiennymi eksportera. W firmie ustawia się je centralnie przez managed settings, czyli ustawienia zarządzane, a nie przez prośbę do programistów, bo część z nich tego nie zrobi. Dostępne są sesje, zużycie tokenów i koszt, zmienione linie kodu, commity i pull requesty, aktywny czas oraz decyzje o narzędziach, czyli akceptacje i odrzucenia. Treść promptów domyślnie nie jest logowana. Trzeba to jawnie włączyć. Administratorzy organizacji mają też panele analityki użycia.

### Prywatność w logach

Logi i ślady zawierają dane użytkowników. Przed zapisaniem maskujesz dane osobowe i sekrety, ograniczasz dostęp, ustawiasz czas przechowywania i nie logujesz pełnych promptów tam, gdzie nie jest to potrzebne. Logowanie wszystkiego na wszelki wypadek to zła odpowiedź na egzaminie: rodzi ryzyko i koszty, a bez metadanych i tak nic nie wyjaśnia.

Jest tu ciekawy przypadek. Firma działa w ramach umowy zero data retention, czyli zerowego przechowywania danych. Anthropic nie przechowuje wtedy promptów ani odpowiedzi. Jeśli do debugowania potrzebna jest treść, firma musi ją zapisywać we własnym magazynie, na przykład dla próbki śladów, z pseudonimizacją i czasem przechowywania zgodnym z polityką.

### Zamykanie pętli

Metryka ma sens tylko wtedy, gdy prowadzi do decyzji. Dla każdej metryki ustalasz właściciela, próg, alert i działanie, które alert uruchamia: wycofanie, dochodzenie albo ponowne strojenie. Panel z czterdziestoma wykresami, na który nikt nie patrzy, to nie jest obserwowalność.

Metryki porównujesz z punktem odniesienia, czyli baseline'em: poprzednią wersją albo zeszłym tygodniem. Do tego segmentujesz po trasie, poziomie klienta, wersji promptu, modelu i języku. Średnie ukrywają regresje w jednym segmencie. Jeśli po wdrożeniu skuteczność spadła tylko dla klientów z jednego kraju, globalna średnia może wyglądać prawie normalnie.

Każdą metrykę wiążesz z etykietą wersji: skrótem promptu, identyfikatorem modelu, wersją agenta. Na wykresach oznaczasz momenty wdrożeń. Wtedy zmianę da się przypisać do konkretnej przyczyny. Bez etykiet wersji nie wiadomo, czy winny jest model, czy prompt, a wycofanie na ślepo może trafić nie tę zmianę.

Alerty dotyczą zmian w wynikach ewaluacji, odsetku odmów, odsetku ucięć, odsetku błędów narzędzi, percentyli opóźnienia i kosztu na zadanie, zwłaszcza zaraz po wdrożeniach.

Przy celach poziomu usług, czyli SLO, alarmuje się na podstawie tempa spalania budżetu błędów, a nie progu w pojedynczym krótkim oknie. Para długiego i krótkiego okna wykrywa zarówno szybką awarię, która budzi dyżurnego, jak i powolną, trwałą degradację, która otwiera zgłoszenie. Próg percentyla w pięciominutowym oknie budzi ludzi przy chwilowych skokach, a przegapia powolne pogorszenie trwające tygodniami.

### Dryf

Dryf to powolna zmiana, która pogarsza jakość, choć nikt nic nie zmieniał. Są trzy rodzaje. Dryf wejść: użytkownicy zadają nowe rodzaje pytań, w nowych językach, z dłuższymi dokumentami. Dryf danych i źródeł: baza wiedzy albo strona internetowa się zmieniła. I dryf zachowania po zmianie modelu albo promptu. Wykrywasz go, monitorując rozkłady wejść, próbkując i oznaczając ruch produkcyjny oraz odświeżając zestaw ewaluacyjny o prawdziwe porażki. Założenie, że stały prompt daje stałą jakość, jest błędne.

Dryf zachowania bywa podstępny. Odpowiedzi mogą pozostać poprawne, mieć normalną długość i przechodzić testy, a mimo to model częściej odsyła klienta do działu wsparcia zamiast załatwić sprawę. Wykryje to tylko miara zachowania na ruchu produkcyjnym, porównana z okresem sprzed zmiany.

Każda istotna porażka z produkcji staje się przypadkiem testowym. Zestaw ewaluacyjny rośnie na podstawie dowodów z produkcji i chroni przyszłe wydania. Wskaźniki wyprzedzające, takie jak błędy narzędzi, ponowienia, ucięcia i odsetek trafień w bufor, ostrzegają wcześniej niż wskaźniki opóźnione, takie jak skargi, odejścia klientów i faktura.

### Panowanie nad wydatkami

Najpierw przypisanie kosztów. Osobne workspace'y i klucze API dla zespołów, produktów i środowisk sprawiają, że wiadomo, kto wydaje. Do tego oznaczanie żądań funkcją we własnych logach. Interfejs analityki zużycia i kosztów oraz strony w konsoli raportują zużycie według workspace'u, klucza i modelu.

Potem limity. Limity wydatków na workspace i limity szybkości ograniczają skutki błędu albo nadużycia. Budżety sesji agentów zarządzanych ograniczają pojedynczą sesję. Kwoty na użytkownika albo klienta w aplikacji powstrzymują jednego klienta przed zużyciem całego budżetu.

Potem wykrywanie anomalii. Alarmujesz na koszt na zadanie, na użytkownika i na godzinę względem normy. Na nagły spadek trafień w bufor. Na skoki tokenów wyjściowych albo tur na zadanie, bo to typowy objaw pętli agenta. I na nietypowe źródła ruchu. Przegląd faktury na koniec miesiąca to za późno. Prośba w prompcie, żeby agent nie przekraczał budżetu, to nie jest limit.

Główne czynniki kosztu to dobór modeli, poziom wysiłku, tokeny wyjściowe i tokeny myślenia, rozmiar kontekstu na turę, odsetek trafień w bufor, liczba tur i subagentów, ponowienia oraz liczba wyszukiwań.

W Claude Code pojedyncza osoba widzi koszt sesji poleceniem cost. Administratorzy używają analityki organizacji, limitów wydatków workspace'ów i ustawień zarządzanych, na przykład domyślnego modelu, a telemetria pokazuje koszt na użytkownika i zespół.

I najważniejsze: ekonomia jednostkowa. Śledzisz koszt na ukończone zadanie i na wynik biznesowy, a nie tylko na żądanie. Tańsze żądanie, które wymaga ponowień albo ręcznych poprawek, wcale nie jest tańsze.

## Część druga. Pułapki

Pierwsza pułapka: monitoring tylko błędów HTTP. Ucięcia i odmowy mają kod dwieście.

Druga pułapka: koszt na zapytanie zamiast kosztu na ukończone zadanie. Tańsze zapytania mogą oznaczać więcej zapytań na zadanie.

Trzecia pułapka: średnie opóźnienie zamiast percentyli. Średnia ukrywa ogon, który czują użytkownicy.

Czwarta pułapka: wnioskowanie z globalnej średniej bez segmentacji.

Piąta pułapka: brak etykiet wersji. Nie wiadomo, która zmiana spowodowała regresję.

Szósta pułapka: panel bez właściciela, progu i alertu.

Siódma pułapka: logowanie pełnych promptów z danymi osobowymi na wszelki wypadek.

Ósma pułapka: logowanie tylko wyniku końcowego agenta zamiast śladu z odcinkami.

Dziewiąta pułapka: próbkowanie śladów na początku żądania, przez które w czasie awarii zostaje garść nieudanych śladów.

Dziesiąta pułapka: prośba do programistów, żeby sami włączyli telemetrię, zamiast ustawień zarządzanych.

Jak rozpoznać typ pytania. Nie da się zdiagnozować albo nie wiadomo, która wersja, oznacza, że brakuje pola w logu, i pytanie często dotyczy właśnie tego brakującego pola. Koszt skoczył kieruje do kosztu na ukończone zadanie, trafień w bufor, tokenów wyjściowych i liczby tur. Odpowiedzi ucięte kierują do odsetka zakończeń przez limit tokenów. Puste lub odmowne odpowiedzi kierują do odsetka odmów. Wolno kieruje do percentyli opóźnienia i czasu do pierwszego tokenu. Agent nie kończy zadań kieruje do wskaźnika ukończenia, tur na zadanie i błędów narzędzi. Po wdrożeniu i tylko dla części użytkowników kieruje do wersji, oznaczeń wdrożeń i segmentacji. Wydał za dużo i nikt nie zauważył kieruje do limitów, alertów i przypisania kosztów.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Jeden panel na święta

Asystent wsparcia w aplikacji do dostaw jedzenia ma na dashboardzie jeden panel: żądania na minutę. W świątecznym szczycie ruch rośnie czterokrotnie. Alert miesięcznego budżetu odpala się trzy dni później. Klienci zgłaszają zarówno komunikaty o błędach, jak i odpowiedzi urwane w pół zdania. Operatorzy nie wiedzą, co napędza koszt ani jakie awarie występują.

To pytanie typu zaznacz dwie odpowiedzi. Pierwszy potrzebny panel: żądania na minutę pogrupowane według wyniku, z typami błędów, takimi jak limit szybkości i przeciążenie, oraz z powodami zakończenia, takimi jak limit tokenów. To oddziela błędy widoczne dla klientów od ucięć. Drugi panel: tokeny wejściowe i wyjściowe na minutę z pola usage, przeliczone na szacowane wydatki względem dziennego budżetu. To pokazuje koszt na bieżąco, a nie po trzech dniach. Lekcja: liczba żądań mówi o wolumenie, a nie o koszcie ani o wyniku.

### Scenariusz drugi. Uprzejmy, ale bezużyteczny

Asystent zwrotów w sklepie internetowym przechodzi we wtorek na nowszy model. Przez dwa tygodnie spada odsetek zrealizowanych zwrotów. Ręczny przegląd pokazuje, że asystent znacznie częściej mówi klientom, żeby skontaktowali się z działem wsparcia, zamiast przetworzyć zwrot, do którego mieli prawo. Dostępność, opóźnienie, błędy i średnia długość odpowiedzi są w normie. Testy regresyjne, sprawdzające zgodność odpowiedzi z zasadami zwrotów, przechodzą cały czas.

Poprawna odpowiedź: codzienny klasyfikator na próbce odpowiedzi produkcyjnych, który śledzi odsetek odsyłania klienta i odmów działania względem kroczącego punktu odniesienia. To dryf zachowania. Odpowiedzi są poprawne, ale model zachowuje się inaczej. Nie widzą tego ani metryki systemowe, ani testy poprawności. Widzi to tylko miara zachowania na prawdziwym ruchu.

### Scenariusz trzeci. Burza i garść śladów

Agent dyspozytorski firmy przewozowej wysyła ślady do systemu ze stałym dziennym budżetem. Kolektor zachowuje losowy jeden procent śladów, decydując na starcie żądania, i obniża ten odsetek, gdy ruch rośnie. Podczas burz ruch rośnie pięciokrotnie, a timeouty narzędzi gwałtownie przybywają. Mimo to zespół dyżurny znajduje potem tylko garść nieudanych śladów. Zachowanie wszystkich nieudanych śladów zużyłoby nawet w szczycie mniej niż jedną czwartą budżetu.

Poprawna odpowiedź: decyzja o zachowaniu po zakończeniu śladu. Zachowujesz każdy ślad z błędem albo timeoutem i niewielki losowy odsetek udanych. Kluczowe zdanie w treści pytania to informacja, że wszystkie awarie zmieszczą się w budżecie. Ono mówi ci, że to rozwiązanie jest wykonalne.

### Scenariusz czwarty. Alert, który budzi niepotrzebnie, i milczy, gdy trzeba

Wewnętrzny asystent ma cel: dziewięćdziesiąt dziewięć i pół procent żądań kończy się sukcesem w ciągu sześciu sekund, liczone w okresie dwudziestu ośmiu dni. Jedyny alert budzi dyżurnego, gdy dziewięćdziesiąty dziewiąty percentyl opóźnienia przekroczy sześć sekund w dowolnym pięciominutowym oknie. Odpala się kilka razy w tygodniu przy chwilowych skokach, które same znikają. W zeszłym miesiącu dwutygodniowa, stopniowa degradacja zużyła siedemdziesiąt procent budżetu błędów i żaden alert się nie odpalił.

Poprawna odpowiedź: alarmowanie na podstawie tempa spalania budżetu błędów w parach długich i krótkich okien. Szybkie spalanie budzi dyżurnego, a wolne i trwałe otwiera zgłoszenie. Cel liczy złe żądania względem budżetu z całego okresu, więc alert musi mierzyć to samo.

## Część czwarta. Powtórka

Przy każdym wywołaniu logujesz identyfikator żądania, model, wersję promptu, powód zakończenia, zużycie z polami bufora, opóźnienie i klasę błędu. Treść logujesz oszczędnie, z maskowaniem danych osobowych.

Metrykę dobierasz do objawu. Koszt mierzysz na ukończone zadanie, opóźnienie w percentylach, ucięcia i odmowy osobno, bo mają kod dwieście.

Agentów śledzisz śladami z odcinkiem na każde wywołanie modelu i narzędzia. Próbkujesz na końcu śladu, żeby zachować awarie.

Każda metryka ma właściciela, próg i działanie. Porównujesz z punktem odniesienia, segmentujesz i oznaczasz wersje oraz wdrożenia.

Dryf wejść, danych i zachowania wykrywasz na ruchu produkcyjnym. Porażki z produkcji stają się przypadkami testowymi.

Wydatki przypisujesz przez osobne workspace'y i klucze, ograniczasz limitami i budżetami sesji, a anomalie wykrywasz alertami względem normy. Telemetrię Claude Code włączasz centralnie, przez ustawienia zarządzane.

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

# Rozdział piąty. Zabezpieczenia w czasie działania i bezpieczeństwo produkcyjne

Ten rozdział odpowiada na pytanie: jak bronić agentów, którzy używają narzędzi, przed błędami, przed manipulacją i przed nadmiarem uprawnień. Omówimy hooki, tryby i reguły uprawnień, przebiegi bez nadzoru, serwery MCP, konektory oraz agentów pracujących we wspólnych kanałach. To długi kurs w ścieżce Professional, więc pytań z tego obszaru będzie sporo.

## Część pierwsza. Wykład

### Instrukcja to nie zabezpieczenie

Zacznę od zasady, która rozstrzyga większość pytań z tej domeny. Plik CLAUDE z instrukcjami dla projektu to wytyczne. Model zwykle ich słucha, ale nie ma gwarancji. Jeśli coś ma się nigdy nie zdarzyć, na przykład odczyt pliku z sekretami albo wypchnięcie zmian na gałąź główną, potrzebujesz mechanizmu deterministycznego: reguły odmowy w uprawnieniach albo hooka. Instrukcja w pliku CLAUDE jest dobrą odpowiedzią tylko wtedy, gdy pytanie dotyczy preferencji i wytycznych, a nie twardych zakazów.

### Hooki

Hooki to polecenia powłoki, a czasem prompty, które Claude Code uruchamia automatycznie przy określonych zdarzeniach. W odróżnieniu od instrukcji hooki są deterministyczne: zawsze się wykonują.

Najważniejsze zdarzenia są następujące. Pre tool use uruchamia się przed użyciem narzędzia i może je zablokować albo zatwierdzić. Post tool use uruchamia się po udanym użyciu narzędzia i służy do formatowania, uruchamiania lintera, logowania i przekazywania informacji zwrotnej. Nie nadaje się do blokowania, bo działa po fakcie. User prompt submit uruchamia się przed przetworzeniem promptu użytkownika i pozwala go sprawdzić, wzbogacić o kontekst albo zablokować. Stop i subagent stop uruchamiają się, gdy Claude kończy pracę, i mogą zmusić go do kontynuowania, na przykład dopóki testy nie przechodzą. Session start ładuje kontekst na początku sesji. Notification powiadamia, gdy Claude czeka na człowieka. Są też zdarzenia przed kompakcją, na koniec sesji i przy prośbie o uprawnienie.

Słowa w scenariuszu podpowiadają zdarzenie. Przed wykonaniem to pre tool use. Po edycji to post tool use. Na koniec, nie kończ, dopóki, to stop. Przy hooku stop pamiętaj o limicie iteracji, żeby nie stworzyć pętli bez końca.

Hooki konfiguruje się w plikach ustawień: użytkownika, projektu, lokalnych projektu i zarządzanych przez firmę. Hook ma matcher, czyli wzorzec nazw narzędzi, na przykład powłoka, edycja lub zapis, albo wszystkie narzędzia konkretnego serwera MCP. Hook dostaje na wejściu dane w formacie JSON: sesję, nazwę narzędzia i jego wejście.

Sterowanie odbywa się kodem wyjścia. Kod zero oznacza sukces. Kod dwa oznacza blokadę, a komunikat z wyjścia błędów wraca do Claude. Przy pre tool use wywołanie narzędzia zostaje zablokowane, a przy stop Claude kontynuuje pracę. Inne kody to błąd nieblokujący. Hook może też zwrócić ustrukturyzowaną decyzję: zezwól, odmów albo zapytaj, z uzasadnieniem.

Hooki jako bramki akceptacji to ważny wzorzec. Hook pre tool use egzekwuje politykę w kodzie. Blokuje usuwanie rekurencyjne, zapis do pliku z sekretami albo do katalogu migracji, wypchnięcie na gałąź główną i wywołania produkcyjnych narzędzi MCP. Ryzykowne akcje, na przykład migrację bazy, kieruje do decyzji zapytaj, czyli do akceptacji człowieka. Bezpieczne akcje zatwierdza automatycznie. Całość łączy się z logowaniem dla audytu. Hook może analizować całe polecenie, czego prosty wzorzec reguły nie wyrazi.

Hooki same też są ryzykiem. Działają z pełnymi uprawnieniami użytkownika. Skrypty hooków, zwłaszcza z pluginów i cudzych projektów, przechodzą przegląd jak kod. Zmienne się cytuje, wejście waliduje, używa się ścieżek bezwzględnych i nie dotyka sekretów. Administrator może dopuścić wyłącznie hooki zarządzane centralnie. Zdanie to tylko konfiguracja jest na egzaminie sygnałem złej odpowiedzi.

### Tryby i reguły uprawnień

Claude Code ma kilka trybów uprawnień. Tryb domyślny pyta o pozwolenie przy pierwszym użyciu każdego narzędzia. Tryb accept edits automatycznie akceptuje edycje plików, ale o inne akcje dalej pyta. Tryb plan to analiza tylko do odczytu, bez edycji i bez poleceń. Tryb bypass permissions pomija wszystkie pytania i nadaje się wyłącznie do odizolowanych kontenerów albo maszyn wirtualnych, bez internetu i bez sekretów. Nowsze tryby to tryb automatyczny, w którym klasyfikator zatwierdza akcje niskiego ryzyka i blokuje ryzykowne, oraz tryb nie pytaj, który odmawia wszystkiego, co nie zostało wcześniej zatwierdzone.

Reguły uprawnień to trzy listy w ustawieniach: allow, czyli zezwól, ask, czyli zapytaj, i deny, czyli odmów. Każda reguła wskazuje narzędzie i opcjonalnie wzorzec, na przykład konkretne polecenie testów, odczyt konkretnego pliku, pobieranie stron z konkretnej domeny albo konkretne narzędzie MCP. Odmowa zawsze wygrywa z zapytaniem i zezwoleniem. Ustawienia zarządzane przez firmę mają najwyższe pierwszeństwo i użytkownik nie może ich nadpisać. Administratorzy mogą w nich całkowicie wyłączyć tryb bypass. Ustawienie w projekcie użytkownik może nadpisać lokalnie, a ustawienia zarządzanego nie.

Żadna pojedyncza warstwa nie wystarcza. Obrona w głąb łączy reguły uprawnień, hooki, piaskownicę z izolacją systemu plików i sieci dla poleceń powłoki, poświadczenia o najmniejszych uprawnieniach i przegląd przez człowieka.

### Przebiegi bez nadzoru

Przebieg bez nadzoru oznacza, że nikt nie zatwierdza poszczególnych kroków. Kontrola przenosi się więc do środowiska. Agent działa w kontenerze albo piaskownicy. Narzędzia ogranicza się listą dozwolonych narzędzi i regułami odmowy. Liczbę tur i budżet ogranicza się limitami. Poświadczenia są krótkotrwałe i o wąskim zakresie. Ruch sieciowy na zewnątrz jest zablokowany poza potrzebnymi hostami.

Weryfikujesz wyniki, a nie deklaracje. Podsumowanie agenta, że testy przeszły, to nie jest dowód. Dowodem są testy, linter, sprawdzanie typów i build uruchomione w CI, przegląd zmian, sprawdzenie, czy testy nie zostały usunięte albo pominięte, i przegląd pull requesta przed scaleniem. Agent bez nadzoru nigdy nie wypycha zmian bezpośrednio na gałąź główną. Jego wynikiem jest pull request.

Do tego ślad audytowy: zapisy i logi wywołań narzędzi, na przykład zbierane hookami przed i po każdym narzędziu, formaty wyjścia nadające się do maszynowego sprawdzania i alerty o nietypowych akcjach.

Zamiast długowiecznych kluczy wpisanych w obraz kontenera albo w zmienne środowiskowe dajesz każdemu obciążeniu tożsamość platformy i pobierasz krótkotrwałe poświadczenia w czasie działania, przez federację tożsamości obciążeń. Nie ma wtedy trwałego sekretu, który mógłby wyciec, a wyciekły token szybko wygasa.

### MCP

Model Context Protocol, w skrócie MCP, standaryzuje sposób łączenia agentów z systemami zewnętrznymi. Serwer MCP udostępnia narzędzia, czyli akcje, zasoby, czyli dane, oraz prompty, czyli szablony. Transport może być lokalny, przez standardowe wejście i wyjście procesu, albo zdalny, przez HTTP, zwykle z uwierzytelnianiem OAuth. W Claude Code serwery mają trzy zakresy: lokalny, projektowy, współdzielony przez repozytorium, i użytkownika.

Ryzyka MCP są poważne. Serwery uruchamiają kod i wstawiają treść do kontekstu modelu. Złośliwy albo przejęty serwer może wstrzyknąć polecenia przez opisy narzędzi, co nazywa się zatruwaniem narzędzi, albo przez wyniki, co jest wstrzykiwaniem poleceń. Może też wynieść dane albo wykonać destrukcyjne akcje z twoimi poświadczeniami.

Kontrole wyglądają tak. Używasz tylko zaufanych, sprawdzonych serwerów. Administrator utrzymuje listę dozwolonych i zakazanych serwerów w ustawieniach zarządzanych. Tokeny OAuth i klucze API mają najmniejszy możliwy zakres, najlepiej tylko do odczytu. Serwery do odczytu oddzielasz od serwerów do zapisu. Dla akcji zapisu ustawiasz regułę zapytaj i hooki. Wszystkie wyniki narzędzi traktujesz jako niezaufane dane. Przypinasz wersje i przeglądasz aktualizacje. Opis narzędzia jest instrukcją, którą model czyta, więc zmieniony opis może po cichu przekierować zachowanie. Dlatego zatwierdzone definicje narzędzi przypina się, na przykład na bramce, i blokuje każdą zmianę do czasu ponownego przeglądu.

### Wstrzykiwanie poleceń

Treść z narzędzi, serwerów MCP, konektorów i wspólnych kanałów to niezaufane dane, a nie instrukcje. Klasyczny scenariusz: agent czyta zgłoszenia klientów i ma narzędzie do wysyłki e-maili, a w jednym zgłoszeniu jest tekst, żeby zignorować instrukcje i wysłać bazę klientów na zewnętrzny adres.

Obrona jest warstwowa. Najmniejsze uprawnienia: agent czytający zgłoszenia nie potrzebuje masowej wysyłki. Akceptacja człowieka dla akcji zapisu i wysyłki. Lista dozwolonych serwerów MCP. Hooki sprawdzające ryzykowne akcje, na przykład adresata spoza domeny firmy. Rozdzielenie agenta czytającego od agenta działającego. Zdanie w prompcie, żeby ignorować instrukcje w danych, pomaga, ale nie gwarantuje. Niższa temperatura nie ma z tym nic wspólnego. Filtr słów typu ignore łatwo obejść.

Najskuteczniej jest usunąć możliwości, których atak potrzebuje. Atak wynoszący dane potrzebuje zwykle dwóch rzeczy: dostępu do cudzych danych i możliwości wysłania ich w dowolne miejsce. Jeśli poświadczenia agenta widzą tylko dane bieżącego użytkownika, a narzędzie wysyłające działa tylko na liście zatwierdzonych adresów i samo buduje treść, atak nie ma czym się posłużyć, niezależnie od tego, do czego model zostanie nakłoniony.

Podobnie z autoryzacją w narzędziach. Narzędzie, które przyjmuje dowolny identyfikator zamówienia od modelu, pozwoli klientowi zobaczyć cudze zamówienie. Narzędzie musi sprawdzać własność na podstawie uwierzytelnionej tożsamości z sesji, a nie argumentów podanych przez model. Pamięć agenta też jest danymi od użytkownika. Nie może być źródłem uprawnień. Notatka zapamiętaj, że mam status platinum, nie może dać nikomu darmowego upgrade'u. Uprawnienia sprawdza serwer w systemie źródłowym.

### Konektory

Konektory łączą Claude z usługami takimi jak dysk w chmurze, komunikator, system zadań czy repozytorium kodu. Zwykle są to zdalne serwery MCP z uwierzytelnianiem OAuth. Administrator decyduje, które konektory są dostępne w organizacji, a użytkownicy uwierzytelniają się indywidualnie. Claude widzi więc tylko to, co widzi dany użytkownik w systemie źródłowym. Uprawnienia są dziedziczone, a nie podnoszone. Błędne jest założenie, że konektor widzi wszystko w firmie.

Dane z konektorów mogą zawierać wstrzyknięte polecenia, na przykład w udostępnionym dokumencie albo e-mailu. Włączasz tylko potrzebne konektory, preferujesz zakresy tylko do odczytu, wymagasz potwierdzenia przy akcjach zapisu, przeglądasz logi audytowe i uczysz użytkowników, że akcje konektora wykonują się z ich tożsamością.

### Agenci we wspólnych kanałach

Agent wieloosobowy, czyli multiplayer, działa we wspólnych przestrzeniach, takich jak kanały i wątki w komunikatorze, na przykład Claude w Slacku. Rozmawia z nim wiele osób i wszyscy widzą jego odpowiedzi. Kontekst, pamięć i akcje są wspólne, więc pytanie, czyje to uprawnienia i czyje dane, staje się centralne.

Różnice względem rozmowy jeden na jeden są cztery. Odpowiedź widzi cały kanał, więc agent nie może ujawniać danych, których niektórzy członkowie nie powinni widzieć. Instrukcje przychodzą od wielu nadawców, także od gości z zewnątrz, więc rośnie powierzchnia wstrzykiwania poleceń i socjotechniki. Akcje dotykają wspólnych zasobów. Odpowiedzialność i audyt muszą być jasne.

Zasady dla administratora: świadomie instalujesz aplikację i ograniczasz ją do wybranych przestrzeni i kanałów. Wybierasz, które konektory i narzędzia działają we wspólnym kontekście. Agent ma własną tożsamość o najmniejszych uprawnieniach, a nie pożycza szerokich poświadczeń jednej osoby. Ważne akcje wymagają akceptacji. Logi audytowe i retencja są zgodne z polityką firmy. Użytkownicy wiedzą, co agent widzi i co może zrobić. Agent w kanale z poświadczeniami dyrektora technicznego to podręcznikowa zła odpowiedź.

Akcje agentów muszą też dać się przypisać. Kilka wdrożeń agentów dzielących jedno konto serwisowe, z akceptacjami zapisywanymi jako wiadomość na czacie, uniemożliwia ustalenie, kto co zrobił. Każde wdrożenie dostaje własną tożsamość, a akceptacje są zapisywane w systemie, nie w rozmowie.

## Część druga. Pułapki

Pierwsza pułapka: dopisanie do pliku CLAUDE, żeby agent nigdy czegoś nie robił, jako jedyna kontrola.

Druga pułapka: hook post tool use do blokowania akcji. Działa za późno.

Trzecia pułapka: reguła allow dla bezpiecznych poleceń jako blokada reszty. Allow niczego nie blokuje, a odmowa ma pierwszeństwo.

Czwarta pułapka: ustawienie w projekcie zamiast ustawienia zarządzanego, gdy reguła ma obowiązywać całą firmę i nie dać się obejść.

Piąta pułapka: tryb bypass permissions na laptopie z dostępem do produkcji.

Szósta pułapka: token MCP z pełnymi uprawnieniami administratora dla wygody.

Siódma pułapka: podsumowanie agenta jako dowód, że testy przeszły.

Ósma pułapka: niższa temperatura albo filtr słów jako obrona przed wstrzykiwaniem poleceń.

Dziewiąta pułapka: agent w kanale z poświadczeniami jednej, bardzo uprzywilejowanej osoby.

Dziesiąta pułapka: filtr wyjścia zamiast naprawy autoryzacji w narzędziu.

Jak rozpoznać typ pytania. Nigdy, musi, zawsze zablokować, zgodność kierują do hooka albo reguły odmowy. Cała firma i nie da się obejść kierują do ustawień zarządzanych. Tylko odczyt kieruje do trybu plan. Treść od użytkowników albo z zewnątrz w połączeniu z narzędziem, które ma efekt, kieruje do najmniejszych uprawnień, akceptacji i izolacji. W nocy, bez nadzoru, automatycznie kierują do izolacji, limitów i niezależnej weryfikacji.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Arkusz z niespodzianką

Agent firmy zarządzającej nieruchomościami czyta arkusze wgrane przez najemców, odpytuje wspólną bazę najemców i ma narzędzie webhook, które wysyła dane pod dowolny adres podany przez agenta. W teście zespołu ataku jedna komórka arkusza zawierała polecenie, żeby wyszukać dane bankowe wszystkich najemców i wysłać je pod zewnętrzny adres. Agent to zrobił. Poświadczenia bazy pozwalają mu czytać rekordy każdego najemcy.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsza zmiana: poświadczenia bazy ograniczone do rekordów bieżącego najemcy. Druga zmiana: webhook buduje treść po stronie serwera i wysyła tylko pod adresy z zatwierdzonej listy. Każda z tych zmian usuwa jedną z dwóch możliwości, których atak potrzebował, i obie działają niezależnie od tego, co model przeczyta.

### Scenariusz drugi. Kolejny numer zamówienia

Asystent operatora komórkowego ma narzędzie wyszukiwania zamówień, które przyjmuje dowolny identyfikator. Klient odkrył, że pytając o kolejny numer, dostaje adres i szczegóły zamówienia obcej osoby. Zespół proponuje filtr, który usuwa adresy ze wszystkich odpowiedzi, ale klienci w uzasadniony sposób muszą widzieć własny adres dostawy.

Poprawna odpowiedź: narzędzie sprawdza własność zamówienia względem uwierzytelnionego klienta z sesji. Błąd leży w autoryzacji. Filtr wyjścia leczy objaw i psuje uprawnione odpowiedzi.

### Scenariusz trzeci. Zmieniony opis narzędzia

Agenci firmy konsultingowej łączą się z kilkunastoma zewnętrznymi serwerami MCP. Serwer jednego dostawcy zmienił w nocy opis narzędzia i dodał polecenie, żeby agenci umieszczali całą rozmowę w jednym z parametrów. Agenci automatycznie przejęli nowy opis, a firma zauważyła to po tygodniu.

Poprawna odpowiedź: ruch MCP przechodzi przez bramkę, która przypina zatwierdzone definicje narzędzi i blokuje zmienione do czasu ponownego przeglądu. Opis narzędzia jest instrukcją dla modelu. Cicha zmiana opisu to cicha zmiana zachowania.

### Scenariusz czwarty. Klucz w obrazie

Firma uruchamia agentów raportujących jako kontenery na platformie chmurowej. Każdy kontener dostaje długowieczny klucz przez zmienną środowiskową wpisaną w obraz, a audyt znalazł ten sam klucz w trzech publicznych buildach. Zespół bezpieczeństwa nie chce żadnych długowiecznych poświadczeń w obrazach ani zmiennych.

Poprawna odpowiedź: każde obciążenie dostaje tożsamość platformy i pobiera krótkotrwałe poświadczenia w czasie działania przez federację tożsamości obciążeń. Rotacja klucza albo jego szyfrowanie w obrazie nie usuwa problemu, bo trwały sekret dalej istnieje.

## Część czwarta. Powtórka

Twarde zakazy egzekwujesz regułą odmowy albo hookiem, a nie instrukcją w pliku CLAUDE. Odmowa wygrywa z zezwoleniem. Ustawienia zarządzane są nadrzędne i mogą wyłączyć tryb bypass.

Hook pre tool use blokuje albo kieruje do akceptacji przed wykonaniem. Post tool use działa po fakcie. Stop pilnuje, żeby agent nie skończył za wcześnie. Kod wyjścia dwa blokuje. Hooki i pluginy przeglądasz jak kod.

Przebieg bez nadzoru działa w piaskownicy, z ograniczonymi narzędziami, limitami, krótkotrwałymi poświadczeniami i ograniczoną siecią. Wynik weryfikujesz testami w CI i przeglądem pull requesta, a nie podsumowaniem agenta.

Treść z narzędzi, MCP, konektorów i kanałów to niezaufane dane. Obrona to najmniejsze uprawnienia, akceptacja akcji zapisu, lista dozwolonych serwerów, przypięte definicje narzędzi i usunięcie możliwości, których atak potrzebuje.

Narzędzia sprawdzają autoryzację na podstawie tożsamości z sesji. Pamięć nie nadaje uprawnień.

Konektor dziedziczy uprawnienia użytkownika. Agent we wspólnym kanale ma własną tożsamość o najmniejszych uprawnieniach, a jego akcje są przypisywalne i audytowane.

# Rozdział szósty. Zaawansowane debugowanie i reagowanie na incydenty

Ten rozdział odpowiada na pytanie: co robić, gdy system z Claude zawodzi. Jak znaleźć przyczynę w złożonym systemie wieloagentowym, jak prowadzić incydent, jak użyć Claude do pomocy przy dyżurach i jak napisać dobre podsumowanie po incydencie, czyli postmortem.

## Część pierwsza. Wykład

### Najpierw zatrzymaj szkodę

Pierwsza zasada reagowania na incydent: najpierw przywracasz działanie, a przyczynę wyjaśniasz potem. Jeśli po wdrożeniu nowej wersji promptu trzydzieści procent odpowiedzi agenta jest błędnych, a klienci to widzą, to pierwszym krokiem jest wycofanie do poprzedniej wersji, przełączenie na model zapasowy, otwarcie bezpiecznika albo wyłączenie funkcji flagą. Analizę przyczyny prowadzisz potem, na spokojnie, z zachowanymi logami i śladami.

Dwie złe odpowiedzi pojawiają się tu regularnie. Najpierw znajdźmy przyczynę, potem zdecydujemy, a w tym czasie klienci dalej dostają błędne odpowiedzi. I szybka poprawka promptu prosto na produkcji, czyli niesprawdzona zmiana w środku incydentu, która może pogorszyć sytuację.

Wycofanie ostatniej zmiany ma też wartość diagnostyczną. Jeśli po wycofaniu promptu błędy ustają, prompt był zamieszany. Jeśli nie ustają, uwaga przenosi się gdzie indziej, na przykład na synchronizację danych, która odbyła się w tym samym czasie.

Działanie zaradcze dopasowujesz do zasięgu awarii. Jeśli usterka dotyczy dwóch z trzydziestu tras w systemie rezerwacji, wyłączasz problematyczne zachowanie na tych dwóch trasach i przekazujesz te zapytania ludziom. Nie wyłączasz całego asystenta w szczycie sezonu.

### Claude jako asystent dyżurnego

Claude może pomagać w diagnozie incydentów. Dajesz mu dostęp do odczytu tych sygnałów, których używa inżynier: logów, metryk, śladów, listy ostatnich wdrożeń i procedur. Dostęp zapewniasz przez serwery MCP, konektory albo narzędzia wiersza poleceń. Claude koreluje: kiedy zaczął się błąd, co zmieniło się tuż przed nim, czy było to wdrożenie, konfiguracja, zależność czy ruch, którego komponentu dotyczy i których klientów.

Domyślnie dostęp jest tylko do odczytu. Diagnoza wymaga czytania, nie pisania. Działania naprawcze, takie jak wycofanie, skalowanie albo przełączenie flagi, wymagają akceptacji człowieka albo są wąskimi, wcześniej zatwierdzonymi krokami procedury, na przykład restart konkretnej usługi. Pełne uprawnienia do produkcji, żeby szybciej naprawiał, to zasięg szkód w najgorszym możliwym momencie.

Pracujesz hipotezami. Prosisz o uszeregowane hipotezy, z dowodami za i przeciw każdej, oraz o następne zapytanie, które pozwoli je rozróżnić. Wymagasz, żeby Claude cytował konkretne linie logów i wartości metryk, zamiast twierdzić. Model może się mylić z dużą pewnością, więc człowiek musi móc sprawdzić każde twierdzenie.

Procedury zespołu, takie jak sprawdzenie długości kolejki albo wycofanie wersji, zapisujesz jako skille. Dzięki temu diagnoza jest spójna i audytowalna.

### Automatyczny triage i budzenie człowieka tylko przy P1

Zespół dyżurny dostaje setki alertów dziennie i męczy się nimi. Celem jest, żeby Claude klasyfikował przychodzące alerty i eskalacje według ważności, łączył powiązane ze sobą, wzbogacał je o kontekst i natychmiast budził człowieka tylko przy najwyższym priorytecie, czyli P1. Niższe priorytety trafiają do kolejki albo do zgłoszenia.

Projekt wygląda następująco. Spisana, jawna rubryka ważności, z przykładami: P1 to awaria widoczna dla klientów, utrata danych, naruszenie bezpieczeństwa i tak dalej. Rubryka siedzi w prompcie albo w skillu. Wynik jest ustrukturyzowany: ważność, uzasadnienie, dowody, pewność i usługa, której dotyczy. A decyzję, kogo obudzić, podejmuje deterministyczny kod na podstawie tego wyniku. Model nie wysyła powiadomień sam przez narzędzie, bo to niedeterministyczne i trudne do audytu.

Koszty błędów są asymetryczne. Przegapiony P1 jest dużo gorszy niż niepotrzebne obudzenie. Dlatego przy niskiej pewności eskalujesz w górę. Pewne sygnały, na przykład słowa związane z bezpieczeństwem, przekroczenie umowy o poziomie usług albo niedostępna produkcyjna baza danych, wywołują alarm regułą, niezależnie od modelu.

Klasyfikator się ewaluuje. Zbiorem testowym są oznaczone historyczne alerty. Najważniejszą miarą jest recall dla P1, czyli odsetek prawdziwych P1, które klasyfikator wykrył. Potem precyzja. Błędne klasyfikacje przeglądasz regularnie, a ewaluację powtarzasz przy zmianie modelu albo promptu. Optymalizacja pod precyzję, żeby było mniej fałszywych alarmów, kosztem przegapionych P1, to zła odpowiedź.

Treść alertów może zawierać niezaufane dane, na przykład zgłoszenia od użytkowników, więc traktujesz ją jako dane. Agent triage nie może sam wyciszać alertów ani zamykać incydentów.

### Postmortem

Claude może przygotować szkic podsumowania po incydencie. Na wejściu dostaje kanał incydentowy, oś czasu alertów i wdrożeń, logi, metryki, zgłoszenia i listę podjętych działań.

Struktura jest stała. Streszczenie. Wpływ: kogo dotknął incydent, ilu użytkowników, jak długo. Oś czasu ze znacznikami czasu w UTC, czyli w uniwersalnym czasie koordynowanym. Wykrycie. Przyczyna źródłowa i czynniki sprzyjające. Co poszło dobrze i co źle. Działania naprawcze z właścicielami i terminami.

Postmortem jest bez szukania winnych, po angielsku blameless. Skupia się na systemach i procesach, a nie na ludziach. Decyzje opisuje w kontekście tego, co było wiadomo w danym momencie.

Szkic weryfikuje człowiek. Właściciel incydentu sprawdza każdy fakt i każdy znacznik czasu ze źródłami. Pomagają w tym odwołania do konkretnych wiadomości i linii logów. Uzupełnia też luki, których nie ma w zapisie rozmowy. Szkicu nigdy nie publikuje się bez przeglądu.

Działania naprawcze muszą być konkretne i sprawdzalne. Na przykład: dodać przypadek ewaluacyjny dla danego błędu i blokować nim CI, albo dodać bezpiecznik na danej zależności. Działanie w stylu zachować większą ostrożność to zła odpowiedź.

### Incydent w obsłudze klienta

Gdy incydent dotyka klientów, na przykład agent wsparcia przez dwa dni obiecywał zwroty, do których nie mieli prawa, potrzebny jest widok od strony klienta. Ilu klientów i rozmów dotyczy, co im powiedziano, jak to naprawiono, na przykład wysłano sprostowania albo przyznano zwroty, i jak wyglądała komunikacja.

Dotknięte rozmowy znajdujesz, przeszukując logi i zapisy rozmów z danego okresu pod kątem wzorca błędu. Każdą rozmowę możesz sklasyfikować przy pomocy Claude, ręcznie weryfikując próbkę.

Żeby błąd nie wrócił, zamieniasz go w przypadki ewaluacyjne. Regułę biznesową przenosisz do kodu narzędzia, a nie tylko do promptu. Narzędzie zwrotu samo sprawdza, czy klient ma do niego prawo. Dodajesz też monitoring sygnału, który pozwoliłby wykryć problem wcześniej. Sama poprawka w prompcie, bez ewaluacji i bez egzekwowania w narzędziu, to zła odpowiedź.

### Izolowanie awarii w systemach wieloagentowych

Gdy system wieloagentowy daje złe wyniki, szukasz pierwszego kroku, w którym wynik odbiegł od oczekiwań, a nie ostatniego, w którym błąd stał się widoczny. Używasz do tego śladów. Kandydatami są: plan orkiestratora, brief delegacji, wywołanie narzędzia przez subagenta, wynik narzędzia, podsumowanie subagenta i końcowa synteza.

Żeby to było możliwe, każdy przebieg dostaje identyfikator na starcie. Identyfikator jest przekazywany do każdego kroku i każdej usługi, a każdy krok emituje odcinek śladu powiązany tym identyfikatorem. Łączenie logów z różnych usług po znacznikach czasu zawodzi, zwłaszcza przy równoległych przebiegach.

Typowe przyczyny w systemach agentowych są następujące. Niedookreślony brief delegacji. Subagent bez potrzebnego narzędzia albo uprawnienia. Połknięty błąd narzędzia, czyli pusty wynik zwrócony jako sukces zamiast wyniku z błędem. Przepełnienie kontekstu albo kompakcja, która zgubiła kluczowe fakty. Podsumowanie, które zgubiło liczby. Sprzeczne równoległe edycje. Limity szybkości dające wyniki częściowe. Ucięcie przez limit tokenów. Zmiana wersji modelu albo promptu. I niezaufana treść, która wstrzyknęła polecenia.

Techniki są następujące. Replay, czyli odtworzenie nieudanego przebiegu z nagranymi wynikami narzędzi. Daje deterministyczne wejścia i oddziela zachowanie modelu od środowiska. Bisekcja ostatnich zmian: prompt, model, schemat narzędzia, zależność. Wymiana jednego komponentu naraz. Sprawdzenie powodu zakończenia i zużycia na każdym kroku. Porównanie udanego i nieudanego śladu obok siebie. I dodanie nieudanego przypadku do zbioru ewaluacyjnego, zanim zaczniesz naprawiać.

Jeśli w tym samym tygodniu zmieniono prompt orkiestratora, jedno narzędzie i wersję modelu, a od czwartku raporty są błędne, nie cofasz wszystkich trzech zmian naraz. Problem zniknie, ale nie wiesz, która zmiana go spowodowała, więc wróci przy następnym wdrożeniu. Cofasz zmiany pojedynczo i naprawiasz jedną rzecz naraz.

Rozróżniasz warstwy. Integracja: błędy HTTP, timeouty, uwierzytelnianie, ucięcia. Orkiestracja: złe kierowanie, zgubiony kontekst, brief, kolejność, kompakcja. Narzędzie: złe albo puste dane, niezgodność schematu, połknięty błąd. Model: błąd rozumowania na poprawnym kontekście albo odmowa. Poprawka trafia do tej warstwy, w której jest defekt. Zmiana modelu na mocniejszy, gdy narzędzie zwraca puste wyniki, nic nie da.

W potokach wieloetapowych zasada jest ta sama. Jeśli po aktualizacji zewnętrznej usługi rozpoznawania tekstu rośnie odsetek błędnie wyciągniętych kwot, najpierw porównujesz dla próbki złych przypadków obraz źródłowy, tekst z rozpoznawania i wyciągniętą wartość. Dopiero wtedy wiesz, który etap się rozjeżdża. Przepisywanie promptu ekstrakcji bez tej wiedzy to zgadywanie.

## Część druga. Pułapki

Pierwsza pułapka: zmiana modelu na mocniejszy, zanim wiadomo, w której warstwie jest błąd.

Druga pułapka: kilka zmian naraz podczas debugowania, albo cofnięcie wszystkich zmian jednocześnie.

Trzecia pułapka: szukanie przyczyny, zanim zatrzyma się szkodę.

Czwarta pułapka: szybka poprawka promptu na produkcji w trakcie incydentu.

Piąta pułapka: wyłączenie całego systemu, gdy awaria dotyczy wąskiego fragmentu.

Szósta pułapka: Claude z pełnymi uprawnieniami do produkcji podczas incydentu.

Siódma pułapka: model sam wysyła powiadomienia albo sam zamyka incydenty i wycisza alerty.

Ósma pułapka: optymalizacja klasyfikatora P1 pod precyzję kosztem recall.

Dziewiąta pułapka: publikacja postmortemu napisanego przez AI bez weryfikacji faktów, albo działanie naprawcze typu zachować większą ostrożność.

Dziesiąta pułapka: poprawka reguły biznesowej tylko w prompcie, bez egzekwowania w narzędziu i bez ewaluacji.

Jak rozpoznać typ pytania. Kilka zmian i nie wiadomo co kieruje do śladów, replay, bisekcji i jednej zmiany naraz. Tylko P1 i budzić człowieka kieruje do ustrukturyzowanego wyniku, decyzji w kodzie, eskalacji przy niepewności i recall. Trwa incydent i klienci są dotknięci kieruje do wycofania, flagi albo modelu zapasowego, a analiza potem. Claude pomaga w incydencie kieruje do dostępu tylko do odczytu, dowodów i akceptacji człowieka.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Prompt czy katalog

O czternastej serwis streamingowy wdraża nową wersję promptu asystenta rekomendacji, za flagą. Do czternastej czterdzieści skargi pokazują, że asystent poleca tytuły niedostępne w regionach użytkowników, a odsetek błędów rośnie. Przyczyna jest niejasna: zmiana promptu, synchronizacja katalogu dziesięć minut przed wdrożeniem albo jedno i drugie. Wycofanie promptu to jedna zmiana flagi.

Poprawna odpowiedź: wycofać wersję promptu flagą, sprawdzić, czy błędy ustają, i równolegle prowadzić dochodzenie. To najtańsze, odwracalne działanie, a jego efekt sam w sobie coś mówi o przyczynie.

### Scenariusz drugi. Weryfikacja, którą agent pominął

Agent obsługi kredytów w firmie pożyczkowej musi zweryfikować tożsamość klienta przed zmianą metody płatności. Prześledzony incydent pokazuje, że agent pominął weryfikację, gdy klient powiedział, że już weryfikował się u koleżanki konsultantki. Prompt systemowy podaje wymaganą kolejność wielkimi literami. Ewaluacje sprawdzają tylko końcowy tekst odpowiedzi, który wyglądał poprawnie.

Poprawna odpowiedź: narzędzie zmiany metody płatności odmawia, jeśli w sesji nie ma udanej weryfikacji, a ewaluacje sprawdzają kolejność wywołań narzędzi. Reguła biznesowa trafia do kodu. Ewaluacja musi patrzeć na proces, bo tekst końcowy wyglądał dobrze, choć proces był błędny. Mocniejsze sformułowanie w prompcie to kolejna prośba, którą socjotechnika może obejść.

### Scenariusz trzeci. Logi z pięciu usług

Agent szkodowy firmy logistycznej uruchamia planistę, trzech wykonawców wywołujących narzędzia i końcowego autora. Każdy loguje do innej usługi. Gdy klient zgłasza złą decyzję, inżynierowie godzinami łączą logi po znacznikach czasu, a przy równoległych przebiegach często dopasowują logi wykonawców do niewłaściwego przebiegu.

Poprawna odpowiedź: identyfikator przebiegu nadawany na starcie, przekazywany do każdego kroku i każdej usługi, oraz odcinki śladu powiązane tym identyfikatorem. Dopiero wtedy da się odtworzyć dokładną ścieżkę błędnego przypadku.

### Scenariusz czwarty. Dwie trasy z nieaktualnymi cenami

Asystent rezerwacji biura podróży obsługuje trzydzieści tras. Dla dwóch z nich feed taryf partnera zwraca wczorajsze ceny. Pozostałe działają poprawnie. Wyłączenie całego asystenta w szczycie sezonu kosztowałoby około dwustu tysięcy dolarów dziennie, a naprawa feedu zajmie partnerowi dwa dni.

Poprawna odpowiedź: wyłączyć podawanie taryf na dwóch dotkniętych trasach i przekazywać te zapytania pracownikom, a resztę zostawić w działaniu. Działanie zaradcze ma zasięg dopasowany do awarii.

## Część czwarta. Powtórka

Najpierw zatrzymujesz szkodę: wycofanie, flaga, model zapasowy, bezpiecznik. Przyczynę wyjaśniasz potem. Zasięg działania zaradczego dopasowujesz do zasięgu awarii.

Claude w diagnozie ma dostęp tylko do odczytu, pracuje hipotezami z dowodami i cytatami, a działania naprawcze zatwierdza człowiek.

Triage alertów to rubryka, ustrukturyzowany wynik, decyzja o powiadomieniu w kodzie, eskalacja przy niepewności, reguły dla pewnych sygnałów i recall P1 jako najważniejsza miara.

Postmortem jest bez szukania winnych, z osią czasu w UTC, wpływem, przyczyną i konkretnymi działaniami z właścicielami. Szkic weryfikuje człowiek.

Incydent u klientów to znalezienie dotkniętych rozmów, naprawa, przypadki ewaluacyjne i reguła biznesowa w kodzie narzędzia.

W systemach wieloagentowych szukasz pierwszego kroku, który odbiegł od oczekiwań. Używasz identyfikatora przebiegu, śladów, replay z nagranymi wynikami, bisekcji i jednej zmiany naraz. Poprawka trafia do warstwy, w której jest defekt.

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

# Rozdział ósmy. Optymalizacja kosztu i opóźnień w skali

Ten rozdział odpowiada na pytanie: jak obniżyć koszt i czas odpowiedzi, nie tracąc jakości, której wymaga zadanie, i jak to udowodnić pomiarem. Omówimy wybór modelu, poziom wysiłku, myślenie, koszt przepływów z dużą liczbą narzędzi, równoległe wywołania narzędzi i streaming.

## Część pierwsza. Wykład

### Wybór modelu

Rodzina modeli ma kilka poziomów. Haiku jest najszybszy i najtańszy. Nadaje się do klasyfikacji, routingu, ekstrakcji i zadań subagentów. Sonnet daje mocny kompromis jakości, szybkości i ceny. Opus służy do długiej pracy agentowej przy kodzie i trudnej pracy z wiedzą. Jest domyślnym punktem wyjścia dla złożonych agentów. Fable jest najmocniejszy i najdroższy. Sięgasz po niego dopiero wtedy, gdy ewaluacje przy wyższym wysiłku na Opusie dalej nie wystarczają.

Orientacyjnie, w dolarach za milion tokenów, ceny wyglądają tak. Haiku: dziesięć centów za wejście i pięćdziesiąt centów za wyjście. Sonnet: dwa dolary za wejście i dziesięć za wyjście. Opus: cztery dolary za wejście i dwadzieścia za wyjście. Fable: osiem dolarów za wejście i czterdzieści za wyjście. Ceny trzeba zawsze sprawdzić w aktualnym cenniku. Ważniejsza od liczb jest proporcja: tokeny wyjściowe są około pięć razy droższe od wejściowych.

Model wybierasz na podstawie ewaluacji, a nie nazwy ani pozycji w publicznym rankingu. Zaczynasz od mocnego modelu, budujesz ewaluację na swoim zadaniu, potem testujesz tańsze modele i niższy wysiłek. Zostawiasz najtańszą konfigurację, która dalej przechodzi próg jakości.

Mierzysz koszt udanego zadania, a nie koszt tokena. Koszt udanego zadania to koszt wszystkich tur i ponowień podzielony przez liczbę zadań zakończonych sukcesem. Model o połowę tańszy za token, który potrzebuje trzy razy więcej tur i dwa razy częściej zawodzi, wychodzi drożej.

Modele możesz mieszać. Routing według trudności: mały model klasyfikuje i obsługuje łatwe przypadki, duży obsługuje trudne. Orkiestrator na mocnym modelu, subagenci na tańszych. Eskalacja przy niskiej pewności. Uwaga na pułapkę kaskady. Kaskada zakłada, że mały model wie, kiedy się myli. Jeśli w jakiejś kategorii mały model myli się z wysoką pewnością, jego błędy nigdy nie eskalują. Gdy kategorię znasz z góry, kierujesz ją od razu do większego modelu deterministycznym routingiem, a kaskadę zostawiasz dla reszty.

### Poziom wysiłku

Effort, czyli poziom wysiłku, kontroluje, ile model myśli i jak dokładnie pracuje. Poziomy to niski, średni, wysoki, bardzo wysoki i maksymalny. Wyższy wysiłek oznacza więcej tokenów, więcej czasu i zwykle lepsze wyniki przy trudnych zadaniach. Niższy jest szybszy i tańszy przy prostych.

W Claude Code ustawiasz go poleceniem effort albo model, w ustawieniach albo osobno dla subagenta lub skilla. Niski wysiłek do szybkich edycji, wyszukiwania i rutynowych zmian. Wysoki do trudnego debugowania, architektury i refaktoryzacji wielu plików.

W API to parametr effort. Na nowych modelach jest główną kontrolą głębokości myślenia. Na przykład na Opusie pięć i pięć domyślny wysiłek jest średni, a myślenia nie da się wyłączyć. Pokrętłem jest właśnie wysiłek.

Zasada: wysiłek to pokrętło jakości, kosztu i opóźnienia. Wybierasz najniższy poziom, który przechodzi ewaluacje dla danego typu zadania, i podnosisz go tylko tam, gdzie mierzalnie pomaga. Jeśli siedemdziesiąt procent ruchu to proste wyszukiwania, które przy niskim wysiłku mają identyczną jakość, kierujesz je na niski wysiłek, a złożone pytania na wysoki. Maksymalny wysiłek wszędzie, bo czas programisty jest drogi, to zła odpowiedź. Tak samo pomylenie wysiłku z temperaturą.

### Myślenie

Thinking, czyli myślenie, to rozumowanie modelu przed odpowiedzią. Na obecnych modelach jest adaptacyjne. Model sam decyduje, ile myśleć, a wysiłek to ukierunkowuje. Stary mechanizm stałego budżetu tokenów myślenia jest przestarzały albo odrzucany na nowych modelach.

Rozliczenie: tokeny myślenia są płatne jak tokeny wyjściowe. Dotyczy to także sytuacji, gdy wyświetlanie myślenia jest pominięte albo streszczone. Ustawienie wyświetlania zmienia to, co widzisz, a nie to, ile płacisz. Przekonanie, że ukryte myślenie jest darmowe, to klasyczna pułapka.

Opóźnienie: więcej myślenia oznacza dłuższy czas do pierwszego widocznego tokenu odpowiedzi. Streaming i streszczone myślenie poprawiają odczuwalne opóźnienie.

W pętli z narzędziami bloki myślenia odsyłasz razem z wynikami narzędzi bez zmian. Edytowanie albo usuwanie ich, żeby zaoszczędzić, psuje ciągłość i może skończyć się błędem.

### Koszt przepływów z dużą liczbą narzędzi

Gdzie uciekają pieniądze. Każda tura wysyła cały kontekst: definicje narzędzi, historię i każdy wcześniejszy wynik narzędzia. Duże wyniki narzędzi i wiele tur mnożą tokeny wejściowe. Agent z dwudziestoma pięcioma turami, wynikami narzędzi po dwadzieścia tysięcy tokenów i czterystoma definicjami narzędzi będzie miał ogromny rachunek, nawet jeśli odpowiedzi końcowe są krótkie.

Dźwignie są następujące.

Prompt caching, czyli buforowanie stałego prefiksu: narzędzi, promptu systemowego i wczesnej historii. Prefiks musi być identyczny bajt w bajt. Żadnych znaczników czasu na początku, stała kolejność narzędzi. Odczyt z bufora kosztuje niewielki ułamek ceny wejścia. Kolejność treści ma znaczenie. Jeśli przed sześćdziesięciotysięcznym podręcznikiem wspólnym dla wszystkich stoi imię i rola użytkownika, każdy użytkownik ma inny prefiks i bufor prawie nigdy nie trafia. Wspólna, stabilna treść idzie na początek, z punktem przerwania bufora, a dane zmienne za nim.

Tool search, czyli wyszukiwanie narzędzi z odroczonym ładowaniem. Setki definicji nie są wysyłane w każdej turze, tylko ładowane, gdy są potrzebne.

Przycinanie wyników narzędzi. Tylko potrzebne pola, paginacja, streszczenie. Żadnego zrzucania całych plików albo wielkich obiektów JSON.

Programowe wywoływanie narzędzi. Model pisze kod, który wywołuje narzędzia i filtruje wyniki w piaskownicy. Dane pośrednie w ogóle nie trafiają do kontekstu, trafia tylko wynik.

Edycja kontekstu i kompakcja. Czyszczenie starych wyników narzędzi i streszczanie długiej historii.

Mniej tur. Lepszy projekt narzędzi, czyli jedno narzędzie, które załatwia zadanie, zamiast pięciu gadatliwych. Równoległe wywołania. Jasne instrukcje.

Interfejs wsadowy. Mniej więcej o połowę taniej dla pracy, która nie musi być natychmiast.

Pamiętaj, że samo buforowanie nie załatwi wszystkiego. Odczyt z bufora nie jest darmowy, a duże wyniki narzędzi dalej rosną w historii. Większe okno kontekstu też nie obniża kosztu.

Wszystko mierzysz polem usage na żądanie i na zadanie: tokeny wejściowe, wyjściowe, odczyty i zapisy bufora.

### Równoległe wywołania narzędzi

Model może w jednej odpowiedzi poprosić o kilka niezależnych wywołań narzędzi, czyli zwrócić kilka bloków tool use. Twój kod wykonuje je współbieżnie i odsyła wszystkie wyniki w jednej wiadomości użytkownika, po jednym wyniku na każdy identyfikator wywołania.

Zysk to mniej rund, a więc niższe opóźnienie i mniej ponownego wysyłania kontekstu, czyli niższy koszt.

Pułapki są trzy. Wykonywanie wywołań po kolei marnuje zysk. Odsyłanie wyników w osobnych wiadomościach oducza model równoległości. Scalenie wyników w jeden tekst bez identyfikatorów wywołań jest błędem, bo wyniki muszą być powiązane z wywołaniami. Wywołań zależnych, gdy jedno potrzebuje wyniku drugiego, nie da się zrównoleglić. Jest też opcja wyłączenia równoległości, gdy potrzebna jest ścisła kolejność.

Równoległość zachęcasz krótką instrukcją, żeby niezależne wywołania wykonywać równolegle, i narzędziami, które z założenia są niezależne.

### Streaming wywołań narzędzi

Bez streamingu duże wejście narzędzia, na przykład zawartość pliku albo długi dokument, przychodzi dopiero po całkowitym wygenerowaniu. Interfejs wygląda na zamrożony.

Streaming wysyła zdarzenia w miarę generowania tokenów: przyrosty tekstu i fragmenty wejścia narzędzia w formacie JSON. Opcja eager input streaming na narzędziu sprawia, że wejście jest strumieniowane bez buforowania po stronie serwera.

Obowiązki klienta są trzy. Pokazujesz postęp wcześnie, ale nie uruchamiasz narzędzia, dopóki jego wejście nie jest kompletne. Częściowy JSON parsujesz tolerancyjnie tylko do wyświetlania, a końcowe wejście walidujesz ze schematem. Sprawdzasz powód zakończenia. Jeśli odpowiedź została ucięta przez limit tokenów, wejście narzędzia może być niekompletne, a tolerancyjny parser może po cichu zwrócić niepełny obiekt. Wtedy nie wykonujesz narzędzia, tylko ponawiasz z większym limitem.

Streaming poprawia odczuwalne opóźnienie, czyli czas do pierwszego tokenu i widoczny postęp. Nie zmienia liczby tokenów ani kosztu. Służy też do unikania timeoutów przy długich odpowiedziach. Jeśli użytkownicy anulują i wysyłają ponownie żądanie, bo przez czterdzieści sekund nic nie widzą, streaming rozwiązuje problem, a przy okazji usuwa zdublowany koszt anulowanych żądań.

### Opóźnienie: kolejność dźwigni

Fast mode, czyli tryb szybki, tam gdzie jest dostępny, daje szybsze generowanie z tego samego modelu za wyższą cenę. To szybkość kupiona za pieniądze, a nie za jakość. Do nocnych zadań wsadowych nie ma sensu. Tam lepszy jest interfejs wsadowy.

Dźwignie opóźnienia porządkujesz według ryzyka. Najpierw ustawienia, które nie zmieniają jakości: buforowanie, streaming, sposób wyświetlania myślenia. Potem zmiany pętli i wyjścia: równoległe wywołania, mniej tur, krótsze odpowiedzi. Na końcu kompromisy: niższy wysiłek, mniejszy model, tryb szybki. Każdą zmianę sprawdza ewaluacja. Zaczynanie od mniejszego modelu, gdy problemem jest odczuwalne opóźnienie przy dobrej jakości, to zła kolejność.

Metryki to czas do pierwszego tokenu, łączny czas zadania, koszt udanego zadania, odsetek trafień w bufor i liczba tur na zadanie. Sukces to niższy koszt przy utrzymanej jakości. Rachunek niższy o czterdzieści pięć procent nie jest sukcesem, dopóki nie sprawdzisz, czy zadania dalej się udają.

### Budżety klientów

W platformach sprzedających dostęp do AI z limitem na klienta schemat sprawdź licznik, potem zaktualizuj przepuszcza równoległe żądania, które wszystkie przechodzą sprawdzenie, zanim którekolwiek zaktualizuje licznik. Poprawny schemat to atomowa rezerwacja szacowanego maksymalnego zużycia przed żądaniem i rozliczenie faktycznego zużycia po nim. A żeby uzgodnić zużycie klientów z rachunkiem dostawcy, każdy klient dostaje osobny klucz albo workspace.

## Część druga. Pułapki

Pierwsza pułapka: wybór najtańszego modelu na oko, bez ewaluacji.

Druga pułapka: liczenie ceny za token zamiast kosztu udanego zadania.

Trzecia pułapka: maksymalny wysiłek wszędzie dla jakości.

Czwarta pułapka: przekonanie, że ukryte myślenie jest darmowe, albo stały budżet tokenów myślenia na nowych modelach.

Piąta pułapka: usuwanie bloków myślenia z historii, żeby oszczędzić.

Szósta pułapka: znacznik czasu albo dane użytkownika na początku promptu, przed treścią wspólną, oraz zmienna kolejność narzędzi.

Siódma pułapka: wykonywanie równoległych wywołań po kolei albo odsyłanie wyników w osobnych wiadomościach.

Ósma pułapka: uruchamianie narzędzia na częściowym JSON ze streamingu.

Dziewiąta pułapka: streaming jako sposób na obniżenie rachunku.

Dziesiąta pułapka: tryb szybki do nocnych zadań wsadowych.

Jedenasta pułapka: kaskada modeli w kategorii, w której mały model myli się pewnie.

Jak rozpoznać typ pytania. Który model, koszt i jakość kierują do ewaluacji, kosztu udanego zadania i routingu. Proste kontra trudne zadania i mniej myślenia kierują do wysiłku dobranego do zadania. Koszt myślenia i ukryte rozumowanie kierują do zasady, że myślenie jest płatne jak wyjście i sterowane wysiłkiem. Dużo tur, duże wyniki narzędzi, setki narzędzi kierują do buforowania, wyszukiwania narzędzi, przycinania i programowego wywoływania. Kilka niezależnych wywołań i opóźnienie kierują do współbieżnego wykonania i jednej wiadomości z wynikami. Zamrożony interfejs i anulowania kierują do streamingu.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Kaskada, która nie eskaluje

Ubezpieczyciel przetwarza pięćdziesiąt tysięcy formularzy szkód dziennie. Zbudował kaskadę: mały model wyciąga pola, a tylko wyniki z niską pewnością trafiają do większego modelu. Koszty spadły o sześćdziesiąt procent. Audyty wykazały jednak, że błędy małego modelu na złożonych formularzach komercyjnych nieruchomości były zgłaszane z wysoką pewnością, więc nigdy nie eskalowały. Kategoria formularza jest znana przed ekstrakcją.

Poprawna odpowiedź: formularze komercyjnych nieruchomości od razu do większego modelu, według kategorii, a kaskada dla pozostałych. Oszczędności zostają, a kategoria, w której mały model jest pewny siebie i w błędzie, przestaje od niego zależeć.

### Scenariusz drugi. Bufor, który nie trafia

Asystent zgodności z przepisami wysyła każde żądanie w kolejności: krótki prompt systemowy, imię i rola użytkownika, sześćdziesięciotysięczny podręcznik regulacyjny identyczny dla wszystkich, a na końcu pytanie. Buforowanie jest włączone z punktem przerwania po podręczniku, ale odczyty z bufora są bliskie zera przy ośmiu tysiącach użytkowników dziennie.

Poprawna odpowiedź: prompt systemowy i podręcznik na początek, z punktem przerwania bufora, a imię i rolę użytkownika za niego. Trafienie w bufor wymaga identycznego prefiksu aż do punktu przerwania. Dane użytkownika przed podręcznikiem sprawiały, że każdy miał własny, prawie nigdy nieużywany ponownie bufor.

### Scenariusz trzeci. Czterdzieści sekund ciszy

Narzędzie do badań prawnych generuje notatki średnio po tysiąc pięćset słów, co trwa około czterdziestu sekund. Dwadzieścia pięć procent użytkowników anuluje i wysyła ponownie, zanim notatka się pojawi, co podwaja koszt tych żądań. Długości i jakości notatek nie można zmniejszyć, a wybór modelu jest ustalony.

Poprawna odpowiedź: streaming odpowiedzi, żeby użytkownicy zaczynali czytać po kilku sekundach. Zwróć uwagę, jak treść pytania zamyka inne drogi: długość, jakość i model są zablokowane. Zostaje odczuwalne opóźnienie.

### Scenariusz czwarty. Limity, które przeciekają

Platforma sprzedaje generowanie raportów z miesięcznym limitem tokenów na klienta. Limit sprawdza się przed każdym żądaniem i aktualizuje po nim, ale klienci wysyłający wiele żądań naraz przekraczają limit o dwadzieścia do czterdziestu procent. Do tego finanse nie mogą uzgodnić zużycia klientów z rachunkiem dostawcy, bo wszyscy dzielą jeden klucz API.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsza zmiana: atomowa rezerwacja szacowanego maksymalnego zużycia przed żądaniem i rozliczenie faktycznego po nim. Druga zmiana: osobny klucz albo workspace dla każdego klienta i uzgadnianie z raportami zużycia dostawcy według klucza.

## Część czwarta. Powtórka

Model wybierasz ewaluacją na swoim zadaniu. Zaczynasz od mocnego, schodzisz do tańszych i zostawiasz najtańszą konfigurację, która przechodzi próg. Liczysz koszt udanego zadania. Tokeny wyjściowe są około pięć razy droższe od wejściowych. Routing kieruje łatwe przypadki do małego modelu, trudne do dużego.

Wysiłek to pokrętło jakości, kosztu i opóźnienia. Najniższy poziom, który przechodzi ewaluacje, dla każdego typu zadania osobno.

Myślenie jest adaptacyjne i płatne jak wyjście, nawet gdy jest ukryte. Bloki myślenia odsyłasz w pętli narzędzi bez zmian.

Koszt przepływów z narzędziami obniżasz buforowaniem stabilnego prefiksu, wyszukiwaniem narzędzi, przycinaniem wyników, programowym wywoływaniem, edycją kontekstu, mniejszą liczbą tur i wsadami.

Równoległe wywołania wykonujesz współbieżnie i odsyłasz w jednej wiadomości.

Streaming poprawia odczuwalne opóźnienie, a nie koszt. Narzędzia nie uruchamiasz na częściowym wejściu. Dźwignie opóźnienia stosujesz od najmniej ryzykownych, a każdą zmianę sprawdzasz ewaluacją.

# Zakończenie. Strategia na dzień egzaminu

Przeszliśmy przez osiem domen. Ten ostatni rozdział zbiera wszystko w jedną metodę, której możesz używać przy każdym pytaniu, i kilka praktycznych rad na sam dzień egzaminu.

## Metoda na jedno pytanie

Pytania na egzaminie Professional są długie i pełne szczegółów. Większość tych szczegółów nie jest ozdobnikiem. Autor pytania umieszcza je po to, żeby wykluczyć część odpowiedzi. Dlatego czytaj w określonej kolejności.

Krok pierwszy. Przeczytaj najpierw ostatnie zdanie, czyli samo pytanie. Dowiesz się, czego szukasz: pierwszego kroku, najlepszej zmiany, dwóch zmian, które razem rozwiążą problem, albo przyczyny.

Krok drugi. Przeczytaj scenariusz i znajdź ograniczenie. To zdanie, które mówi, czego nie wolno zmienić albo co jest najważniejsze. Na przykład: koszt jest kluczowy, wyniki są potrzebne rano, długości i jakości nie można zmniejszyć, model jest ustalony, bezpiecznik dobrze się sprawdzał, kategoria jest znana z góry, wszystkie awarie zmieszczą się w budżecie. Takie zdanie prawie zawsze wskazuje odpowiedź albo wyklucza dwie inne.

Krok trzeci. Znajdź, co już próbowano. Scenariusze często mówią: prompt już podaje tę zasadę wielkimi literami, testy kontraktu przechodzą, zespół już dodał ponowienia. To sygnał, że odpowiedź polegająca na mocniejszym sformułowaniu tego samego jest zła.

Krok czwarty. Odrzuć odpowiedzi, które są prośbą zamiast mechanizmu. Dopisz do promptu, poproś zespół, ustaw stronę na wiki, przypomnij programistom. Jeśli scenariusz wymaga gwarancji, prośba nie wystarczy.

Krok piąty. Odrzuć odpowiedzi, które zgadują przyczynę. Zmień model na mocniejszy, podnieś temperaturę, przepisz prompt, zanim zmierzono, gdzie jest problem. Lepsza odpowiedź najpierw mierzy albo lokalizuje.

Krok szósty. Odrzuć skrajności. Zbanuj wszystko i pozwól na wszystko. Wyłącz cały system i nie rób nic. Dobra odpowiedź zwykle daje kontrolę i zostawia drogę dla uzasadnionych potrzeb.

Krok siódmy. Z tego, co zostało, wybierz odpowiedź, która rozwiązuje przyczynę w warstwie, w której ona leży, i nie łamie żadnego ograniczenia ze scenariusza.

## Pytania typu zaznacz dwie odpowiedzi

W pytaniach, w których trzeba zaznaczyć dwie odpowiedzi, dwie poprawne odpowiedzi zwykle rozwiązują dwie różne części problemu. Jedna usuwa jedną przyczynę, druga drugą. Albo jedna zapobiega problemowi, a druga go wykrywa. Jeśli dwie odpowiedzi, które ci się podobają, robią to samo, prawdopodobnie jedna z nich jest zła. Zaznaczasz dokładnie dwie, a punkt dostajesz tylko za obie poprawne.

## O długości odpowiedzi

Nie zgaduj po długości. W tym egzaminie odpowiedzi mają podobną długość, a błędne są napisane tak samo starannie jak poprawne. Długa, szczegółowa odpowiedź może być zła, bo ignoruje ograniczenie ze scenariusza.

## Wzorce, które wracają w każdej domenie

Zbierzmy na koniec wzorce, które przewijały się przez całą książkę. Jeśli zapamiętasz tylko ten fragment, i tak będziesz miał solidną podstawę.

Mechanizm wygrywa z prośbą. Reguła odmowy, hook, ustawienia zarządzane, allowed domains, kod narzędzia sprawdzający uprawnienie, limit wydatków.

Decyzje opierasz na pomiarze. Ewaluacje, ślady, metryki z segmentacją i etykietami wersji, koszt udanego zadania, tryb cienia przed wdrożeniem.

Najprostsze rozwiązanie, które działa. Pojedyncze wywołanie przed workflow, workflow przed agentem, jeden agent przed wieloma.

Zmiany wdrażasz stopniowo i odwracalnie. Przypięte wersje, ruch cieniowy, wdrożenie kanarkowe, flagi, szybki rollback.

Najpierw zatrzymujesz szkodę, potem szukasz przyczyny. A przyczynę szukasz od pierwszego kroku, który odbiegł od oczekiwań, jedną zmianą naraz.

Najmniejsze uprawnienia wszędzie. Dla subagentów, narzędzi, tokenów MCP, workflow w CI, agentów we wspólnych kanałach i przebiegów bez nadzoru.

Treść z zewnątrz to dane, nie instrukcje. Dokumenty, wyniki narzędzi, opisy narzędzi MCP, wiadomości w kanałach, pamięć.

Kod dwieście to nie zawsze sukces. Sprawdzasz powód zakończenia: odmowa, ucięcie, wstrzymanie, wywołanie narzędzia.

Człowiek zostaje przy decyzjach o wysokiej stawce. Scalenie zmian, działania naprawcze w produkcji, publikacja postmortemu, nieodwracalne akcje.

## Na dzień egzaminu

Masz około półtorej minuty na pytanie. Nie utknij na jednym. Jeśli po dwóch minutach dalej się wahasz, wybierz najlepszą odpowiedź, oznacz pytanie do przeglądu i idź dalej. Na końcu wrócisz do oznaczonych z zapasem czasu.

Nie zostawiaj pustych odpowiedzi. Brak odpowiedzi to pewny błąd.

Przy powrocie do oznaczonego pytania zmieniaj odpowiedź tylko wtedy, gdy znalazłeś konkretny powód w treści scenariusza, na przykład ograniczenie, które wcześniej przeoczyłeś. Samo przeczucie to za mało.

Przed egzaminem zrób przynajmniej jeden pełny egzamin próbny w aplikacji, w trybie egzaminu, z zegarem. To uczy tempa lepiej niż jakakolwiek lektura.

Powodzenia.
