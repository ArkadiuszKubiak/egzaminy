# Rozdział szósty. MCP i integracja z systemami firmy

Najważniejsze dane firmy rzadko leżą w plikach projektu. Są w bazie zgłoszeń, w magazynie albo w archiwum umów. W tym rozdziale połączymy z nimi Claude tak, żeby z jednego połączenia mogło korzystać wiele aplikacji.

## Po co powstał MCP

Zacznijmy od problemu. Załóżmy, że masz pięć aplikacji i pięć systemów, a każda para potrzebuje osobnej integracji. To dwadzieścia pięć połączeń do napisania i utrzymania. Rozwiązuje to otwarty standard o nazwie Model Context Protocol, w skrócie MCP. Dla każdego systemu piszesz jeden serwer, a korzysta z niego każda aplikacja, która zna ten standard.

W pytaniach spotkasz trzy role. Host to aplikacja, na przykład Claude Code. Klient to jej część, która utrzymuje połączenie. Serwer udostępnia jakiś system, na przykład bazę zgłoszeń.

## Co udostępnia serwer

Serwer może dać aplikacji trzy rodzaje rzeczy. Najłatwiej odróżnić je po tym, kto o nich decyduje. Narzędzia, po angielsku tools, wywołuje model. To działania, na przykład utworzenie zgłoszenia. Zasoby, po angielsku resources, wybiera użytkownik albo aplikacja. To dane do odczytu, które mają własne adresy. Szablony, po angielsku prompts, uruchamia użytkownik. W Claude Code widać je jako komendy z ukośnikiem.

Przy budowie serwera obowiązują zasady, które znasz ze zwykłych narzędzi: dobre opisy i krótkie wyniki. Dane wejściowe sprawdza sam serwer, bo argumenty podaje model.

### Przypadek. Dwa tysiące wzorów umów

Firma prawnicza chce udostępnić przez MCP dwa tysiące dokumentów tylko do odczytu. Użytkownicy mają je przeglądać i dołączać do rozmowy. Model nie powinien przy tym wykonywać żadnych działań. Który rodzaj wybrać?

### Rozwiązanie

Zasoby. Dokumenty mają adresy, a o ich dołączeniu decyduje użytkownik. Narzędzie byłoby błędną odpowiedzią, bo wtedy decydowałby model.

## Gdzie działa serwer

Wiesz już, co serwer udostępnia. Może działać na twoim komputerze albo zdalnie. Serwer lokalny rozmawia z aplikacją przez standardowe wejście i wyjście programu. Ten sposób nazywa się w skrócie stdio. Serwer zdalny używa sposobu o nazwie streamable HTTP. Pasuje on wtedy, gdy z serwera korzysta wiele osób. Każda loguje się własnym kontem, a służy do tego standard OAuth.

### Przypadek. Serwer, który znika

Własny serwer lokalny działa w testach, ale w Claude Code losowo się rozłącza. W jego kodzie są zwykłe polecenia, które wypisują na ekran komunikaty pomocnicze. Co psuje połączenie?

### Rozwiązanie

Komunikaty trafiają na standardowe wyjście, a tym samym kanałem serwer rozmawia z aplikacją. Każda dodatkowa linia psuje tę rozmowę. Komunikaty trzeba wysyłać na wyjście błędów. Dłuższy czas oczekiwania nie pomoże.

## MCP, skill czy własne narzędzie

Serwer MCP to nie jedyny sposób, żeby dać Claude nowe możliwości. Egzamin często pyta, który sposób wybrać. Pierwszy sposób to wbudowane narzędzia, takie jak czytanie plików i wyszukiwanie w sieci. Jeśli wystarczą, nie dodawaj nic więcej. Drugi sposób to własne narzędzie w kodzie. Pasuje, gdy potrzebuje go tylko jedna aplikacja. Trzeci sposób to serwer MCP, gdy z tego samego systemu ma korzystać wiele aplikacji. Czwarty sposób to skill, gdy modelowi nie brakuje dostępu, tylko wiedzy, jak coś zrobić.

Najczęściej myli się dwa ostatnie. MCP daje dostęp, a skill daje umiejętność. Mogą też działać razem. Serwer łączy z bazą zgłoszeń, a skill opisuje, jak w tej firmie zamyka się zgłoszenie.

### Przypadek. Wewnętrzne API dla wielu aplikacji

Firma ma wewnętrzne API ze stanami magazynowymi. Mają z niego korzystać trzy różne aplikacje z Claude. Zespół magazynu chce rozwijać to połączenie we własnym tempie. Co powinien zbudować?

### Rozwiązanie

Serwer MCP. Wskazują na niego dwie informacje: wiele aplikacji i niezależne utrzymanie. Własne narzędzie trzeba by powielić trzy razy. Skill opisałby procedurę, ale nie dałby dostępu do systemu.

## Konfiguracja w Claude Code

Załóżmy, że serwer jest gotowy i chcesz dodać go do Claude Code. Wybierasz wtedy jeden z trzech zakresów. Zakres lokalny, po angielsku local, jest domyślny. Serwer masz tylko ty i tylko w tym projekcie. Zakres projektu, po angielsku project, zapisuje konfigurację w repozytorium, w pliku punkt MCP punkt JSON. Dostaje ją więc cały zespół. Taki serwer każda osoba musi najpierw zatwierdzić, bo uruchamia on kod na jej komputerze. Zakres użytkownika, po angielsku user, obejmuje wszystkie twoje projekty.

W pliku zespołu nie ma haseł ani kluczy. Wpisujesz tam tylko nazwę zmiennej środowiskowej, a wartość każdy trzyma u siebie.

## Gdy narzędzi jest za dużo

Serwery dodaje się łatwo, więc szybko robi się ich za dużo. Dwanaście serwerów może wnieść trzysta narzędzi. Ich opisy zajmują kontekst i utrudniają modelowi wybór. Włączaj tylko te serwery, których potrzebujesz. Jeśli narzędzi nadal jest dużo, użyj wyszukiwania narzędzi, po angielsku tool search. Pełny opis ładuje się wtedy dopiero w razie potrzeby.

Pamiętaj też o buforze promptu. Narzędzia stoją na samym początku żądania. Dodanie serwera w środku sesji albo zmiana kolejności narzędzi unieważnia więc cały bufor.

Uprawnienia ustawiasz dla pojedynczych narzędzi serwera. Możesz zezwolić na czytanie zgłoszeń, pytać o zgodę przy tworzeniu i zabronić usuwania. To lepsze niż zgoda na cały serwer.

## Zaufanie do cudzych serwerów

Nie każdy serwer piszesz samodzielnie. Cudzy serwer MCP to kod, który działa z twoimi uprawnieniami, więc może zrobić coś, czego nie chcesz. Jest też źródłem tekstu, a w tekście mogą być ukryte polecenia dla modelu. Zajmiemy się nimi w rozdziale ósmym.

Popularność serwera nie dowodzi, że jest bezpieczny. Przejrzyj jego kod, przypnij konkretną wersję i daj mu jak najmniej uprawnień. Tak samo traktuj cudze skille, bo one też zawierają skrypty. Firma może dodatkowo dopuścić tylko serwery z własnej listy, zapisanej w ustawieniach zarządzanych.

## Odpowiedzi z dokumentów firmy

Oprócz systemów firma ma też dokumenty. Odpowiadanie na ich podstawie nazywa się w skrócie RAG. Ma dwie odmiany. W odmianie klasycznej kod najpierw wyszukuje pasujące fragmenty, a potem dołącza je do promptu. Jest to szybkie i przewidywalne. W odmianie agentowej model dostaje narzędzia do wyszukiwania i sam decyduje, czego szukać. Lepiej radzi sobie z pytaniami, które wymagają kilku kroków, ale zużywa więcej czasu i tokenów.

Samo wyszukiwanie zwykle porównuje znaczenie pytania ze znaczeniem fragmentów. Możesz poprawić je na dwa sposoby. Pierwszy sposób to dopisanie do fragmentu, z jakiego dokumentu i rozdziału pochodzi. Po angielsku nazywa się to contextual retrieval. Drugi sposób to ponowne uszeregowanie wyników, po angielsku reranking. Wybiera ono najlepsze fragmenty spośród wielu kandydatów.

### Przypadek. Kod błędu, którego nie widać

Wyszukiwarka w bazie pomocy porównuje tylko znaczenie tekstów. Klient pyta o konkretny kod błędu, a dostaje artykuły na podobny temat, ale o innym kodzie. Czego brakuje?

### Rozwiązanie

Dopasowania dokładnych słów. Dla porównywania znaczeń dwa różne kody wyglądają prawie tak samo. Wyszukiwanie hybrydowe łączy obie metody: słowa znajdują dokładny kod, a znaczenie znajduje opis problemu. To samo dotyczy numerów części i nazw produktów.

## Na koniec rozdziału

Przy pytaniu o integrację ustal najpierw, czego brakuje: dostępu do systemu czy wiedzy, jak działać. Potem sprawdź, ile aplikacji ma z tego korzystać. Te dwie odpowiedzi zwykle wskazują rozwiązanie. Aplikacja ma już narzędzia i dane, więc w następnym rozdziale sprawdzimy, czy działa dobrze.
