# Rozdział szósty. MCP i integracja z systemami firmy

Ten rozdział odpowiada na pytanie: jak połączyć Claude z istniejącymi systemami tak, żeby połączenie dało się używać wielokrotnie i bezpiecznie? Narzędzia i MCP to prawie jedenaście procent egzaminu. Wybór sposobu rozszerzenia był tematem oficjalnego pytania przykładowego.

## Część pierwsza. Wykład

### Czym jest MCP

Model Context Protocol, w skrócie MCP, to otwarty standard łączenia aplikacji AI z systemami zewnętrznymi. Bez niego każda aplikacja potrzebuje osobnej integracji z każdym systemem. Z nim piszesz jeden serwer, a korzysta z niego wiele aplikacji.

Host to aplikacja, na przykład Claude Code. Klient działa wewnątrz hosta i utrzymuje połączenie. Serwer udostępnia możliwości jakiegoś systemu, na przykład bazy zgłoszeń.

### Trzy rodzaje możliwości

Serwer MCP może udostępnić trzy rodzaje elementów. Najłatwiej odróżnić je po tym, kto o nich decyduje.

Tools, czyli narzędzia, wywołuje model. To akcje, na przykład utwórz zgłoszenie albo wyszukaj klienta.

Resources, czyli zasoby, kontroluje aplikacja albo użytkownik. To dane do odczytu pod określonym adresem, na przykład wzór umowy dołączony do rozmowy.

Prompts, czyli szablony promptów, uruchamia użytkownik. W Claude Code pojawiają się jako komendy.

### Transport

Stdio to transport lokalny. Host uruchamia serwer jako proces na tym samym komputerze i rozmawia z nim przez standardowe wejście i wyjście. Wynika z tego ważna pułapka. Standardowe wyjście należy do protokołu, więc każda dodatkowa linia, na przykład komunikat diagnostyczny, psuje komunikację. Logi kierujesz na standardowe wyjście błędów.

Streamable HTTP to transport zdalny. Pasuje do serwera, z którego korzysta wiele osób, i współpracuje z autoryzacją OAuth. Zastąpił starszy transport oparty na zdarzeniach wysyłanych przez serwer.

### Jaki sposób rozszerzenia wybrać

To jedno z najważniejszych rozróżnień na egzaminie. Są cztery możliwości.

Wbudowane narzędzia, gdy wystarcza to, co już jest: czytanie plików, powłoka, wyszukiwanie w sieci. Same z siebie nie znają jednak wewnętrznych systemów firmy.

Własne narzędzie w kodzie aplikacji, gdy logika jest potrzebna w jednej aplikacji i mocno z nią związana.

Skill, gdy modelowi brakuje wiedzy, jak coś zrobić: procedury, zasad, kolejności kroków, gotowych skryptów.

Serwer MCP, gdy potrzebne jest połączenie z systemem, z którego ma korzystać wiele aplikacji, a integracja ma być utrzymywana niezależnie.

Krótko mówiąc, MCP daje dostęp, a skill daje umiejętność. Często działają razem: serwer łączy z systemem zgłoszeń, a skill opisuje, jak w tej firmie zamyka się zgłoszenie.

### Budowa serwera

Serwer najłatwiej napisać oficjalnym SDK, na przykład w Pythonie albo TypeScripcie. Obowiązują te same zasady co przy zwykłych narzędziach: dobre opisy, jasne schematy, mało narzędzi, zwięzłe wyniki i błędy, które mówią, co poprawić. Wejście walidujesz w serwerze, bo argumenty pochodzą od modelu.

### Zakresy konfiguracji

W Claude Code serwer dodaje się w jednym z trzech zakresów. Local, czyli lokalny, to ustawienie domyślne: tylko ty i tylko ten projekt. Project, czyli projektowy, zapisuje konfigurację w pliku punkt mcp punkt json w repozytorium, więc dostaje ją cały zespół. Każda osoba musi taki serwer najpierw zatwierdzić. User, czyli użytkownika, to twoje serwery we wszystkich projektach.

W pliku projektowym nie ma sekretów. Wpisujesz tam odwołanie do zmiennej środowiskowej, a wartość każdy ma u siebie.

### Uprawnienia i dużo narzędzi

Reguły uprawnień mogą dotyczyć pojedynczego narzędzia konkretnego serwera. Dzięki temu zezwalasz na odczyt zgłoszeń, pytasz o zgodę przy tworzeniu i zabraniasz usuwania. To lepsze niż zgoda na cały serwer albo jego całkowita blokada.

Każde narzędzie zajmuje miejsce w kontekście. Dwanaście serwerów i trzysta narzędzi to duży koszt i gorszy wybór narzędzi. Włączasz tylko potrzebne serwery, a przy dużej liczbie używasz tool search, czyli wyszukiwania narzędzi z ładowaniem dopiero w razie potrzeby.

Definicje narzędzi stoją na samym początku żądania. Dlatego dodanie serwera w środku sesji albo zmiana kolejności narzędzi unieważnia bufor promptu.

### Zaufanie do cudzych serwerów

Serwer MCP to kod, który działa z twoimi uprawnieniami, i źródło treści, która trafia do modelu. Ryzyka są więc dwa. Kod może robić coś, czego nie chcesz. A treść może zawierać ukryte polecenia. Popularność nie jest dowodem bezpieczeństwa. Sprawdzasz źródło, przypinasz wersję, dajesz najmniejsze uprawnienia i wymagasz zgody przy wrażliwych akcjach. Organizacja może prowadzić centralną listę dozwolonych serwerów.

### RAG w dwóch odmianach

RAG, czyli generowanie wspomagane wyszukiwaniem, pozwala odpowiadać na podstawie dokumentów firmy. W odmianie klasycznej kod najpierw wyszukuje pasujące fragmenty, a potem dołącza je do promptu. W odmianie agentowej model dostaje narzędzia wyszukiwania i sam decyduje, czego szukać i czy szukać dalej.

Klasyczna jest prosta, szybka i przewidywalna. Agentowa lepiej radzi sobie z pytaniami wymagającymi kilku kroków, ale kosztuje więcej czasu i tokenów.

Jakość wyszukiwania poprawiają trzy rzeczy. Wyszukiwanie hybrydowe łączy podobieństwo znaczeń z dopasowaniem dokładnych słów. Kontekst dodany do fragmentu mówi, z jakiego dokumentu i rozdziału pochodzi. Reranking, czyli ponowne uszeregowanie, wybiera najlepsze z wielu kandydatów.

### Tożsamość i sekrety

Każde połączenie ma działać z najmniejszymi uprawnieniami. Dla serwera GitHub oznacza to token ograniczony do wybranych repozytoriów i akcji albo logowanie OAuth, a nie token z pełnym dostępem.

Ludzie logują się przez firmowe logowanie jednokrotne. Maszyny, na przykład zadania w systemie ciągłej integracji, powinny używać workload identity federation, czyli federacji tożsamości. Zadanie potwierdza, kim jest, i dostaje krótkotrwałe poświadczenie. Nie ma wtedy długowiecznego klucza, który mógłby wyciec.

Środowiska rozdzielasz: osobne klucze i osobne workspace dla rozwoju, testów i produkcji. Dzięki temu wyciek albo błąd w jednym nie dotyka drugiego.

### Wymagania regulowane

W branżach regulowanych pojawiają się dodatkowe pytania. Gdzie dane są przetwarzane, czyli rezydencja danych. Jak długo są przechowywane, w tym zero data retention, czyli brak przechowywania. Czy istnieje odpowiednia umowa, na przykład dla danych medycznych. Czy jest ślad audytowy. Tych rzeczy nie zapewnia prompt. Zapewniają je umowa, region, platforma i konfiguracja.

## Część druga. Pułapki

Pierwsza pułapka: skill zamiast MCP, gdy potrzebny jest dostęp do systemu, albo MCP zamiast skilla, gdy brakuje tylko procedury.

Druga pułapka: kopiowanie tego samego narzędzia do pięciu aplikacji.

Trzecia pułapka: logi na standardowym wyjściu w serwerze stdio.

Czwarta pułapka: token wpisany do pliku konfiguracji w repozytorium.

Piąta pułapka: narzędzie zamiast zasobu dla dokumentów, które użytkownik tylko dołącza.

Szósta pułapka: wszystkie serwery włączone na wszelki wypadek.

Siódma pułapka: serwer uznany za bezpieczny, bo ma wiele gwiazdek.

Ósma pułapka: samo wyszukiwanie semantyczne dla kodów błędów i numerów części.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Wewnętrzne API dla wielu aplikacji

Firma ma wewnętrzne REST API ze stanami magazynowymi. Mają z niego korzystać trzy różne aplikacje z Claude, a zespół magazynu chce rozwijać integrację we własnym tempie.

Właściwy wybór to serwer MCP. Kluczowe słowa to wiele aplikacji i niezależne utrzymanie. Własne narzędzie trzeba by powielić trzy razy. Skill opisałby procedurę, ale nie dałby dostępu. Wbudowane narzędzia nie sięgają same do dowolnych wewnętrznych systemów.

### Scenariusz drugi. Dwa tysiące wzorów umów

Firma prawnicza chce udostępnić dwa tysiące dokumentów tylko do odczytu. Użytkownicy mają je przeglądać i dołączać do rozmowy, a model nie powinien przy tym wywoływać żadnych akcji.

To opis zasobów, czyli resources. Dane mają adresy, a decyduje użytkownik albo aplikacja.

### Scenariusz trzeci. Serwer, który znika

Własny serwer stdio działa w testach, ale losowo rozłącza się w Claude Code. W kodzie są zwykłe polecenia print.

Komunikaty trafiają na standardowe wyjście i mieszają się z protokołem. Trzeba je przenieść na wyjście błędów. Zwiększanie limitów czasu nie pomoże.

### Scenariusz czwarty. Kod błędu, którego nie widać

Wyszukiwarka w bazie pomocy używa tylko podobieństwa znaczeń. Pytanie o konkretny kod błędu zwraca artykuły na podobny temat, ale o innym kodzie.

Rozwiązanie: wyszukiwanie hybrydowe. Dopasowanie słów kluczowych znajduje dokładny kod, podobieństwo znaczeń znajduje opis, a reranking porządkuje wyniki.

### Scenariusz piąty. Klucz, który był ważny tygodniami

W logach zadania ciągłej integracji wyciekł długowieczny klucz API. Był ważny przez wiele tygodni, zanim ktoś to zauważył. Dział bezpieczeństwa chce całkiem usunąć takie klucze z tego systemu.

Odpowiedź: workload identity federation. Zadanie dostaje krótkotrwałe poświadczenie w chwili uruchomienia. Częstsza rotacja klucza zmniejszyłaby ryzyko, ale klucz nadal by istniał.

## Część czwarta. Powtórka

MCP to standard połączeń. Narzędzia wywołuje model, zasoby kontroluje aplikacja, prompty uruchamia użytkownik.

Stdio lokalnie, z logami na wyjściu błędów. Streamable HTTP zdalnie, z OAuth.

MCP daje dostęp, skill daje umiejętność. Własne narzędzie służy jednej aplikacji.

Zakresy to lokalny, projektowy i użytkownika. Sekrety zostają w zmiennych środowiskowych.

Uprawnienia ustawiasz dla pojedynczych narzędzi. Włączasz tylko potrzebne serwery.

RAG klasyczny wyszukuje przed wywołaniem, agentowy w trakcie. Hybryda pomaga przy dokładnych kodach.

Maszyny używają krótkotrwałych poświadczeń, a środowiska są rozdzielone.
