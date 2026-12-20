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
