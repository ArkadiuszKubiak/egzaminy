# Rozdział dziewiąty. Od wymagań do wdrożenia i ponownego użycia

Ten rozdział odpowiada na pytanie: jak poprowadzić rozwiązanie z Claude od rozmowy z klientem, przez produkcję, aż po wykorzystanie w kolejnym projekcie? To serce największej domeny egzaminu, czyli aplikacji i integracji.

## Część pierwsza. Wykład

### Wymagania

Projekt zaczyna się od potrzeby biznesowej, a nie od wyboru modelu. Zdanie chcemy asystenta AI nie jest wymaganiem. Pytasz, jaki problem ma zniknąć, kto będzie użytkownikiem i po czym poznacie sukces.

Wymagania funkcjonalne mówią, co system robi. Niefunkcjonalne mówią, jak dobrze: dokładność, czas odpowiedzi, koszt, dostępność. Jedne i drugie zapisujesz tak, żeby dało się je zmierzyć. Osobno zbierasz ograniczenia: gdzie mogą być przetwarzane dane, jakie przepisy obowiązują, jaki jest budżet i z jakimi systemami trzeba się połączyć. Ograniczenia zbierasz na początku, bo potrafią przekreślić gotową architekturę.

Z wymagań wynikają decyzje projektowe. Pierwsze słowa w ciągu sekundy oznaczają strumieniowanie, sprawdzony model, odpowiedni wysiłek i buforowanie. Raport raz w miesiącu oznacza przetwarzanie wsadowe.

### Czy model to właściwe narzędzie

Nie każdy problem potrzebuje modelu językowego. Obliczenia według stałego wzoru, sortowanie i proste reguły lepiej wykonuje zwykły kod: szybciej, taniej i za każdym razem tak samo. Model jest dobry tam, gdzie jest język, niejednoznaczność i różnorodność. Najczęściej najlepsze jest połączenie: kod liczy, a model wyjaśnia wynik.

Jeśli model jest potrzebny, wybierasz najprostszy poziom: jedno wywołanie, potem przepływ, potem agent. Od razu ustalasz też, gdzie decyduje człowiek. W obszarach regulowanych, takich jak kredyty, model zbiera dowody i przygotowuje rekomendację, a decyzję podejmuje człowiek, który za nią odpowiada.

### Cykl życia

Etapy są następujące. Discovery, czyli rozpoznanie. Prototyp, który sprawdza, czy to w ogóle działa. Iteracje sterowane ewaluacją. Pilotaż z ograniczoną grupą. Produkcja. Monitorowanie. A na końcu wycofanie, zaplanowane i z komunikatem dla użytkowników.

Prototyp nie jest produktem. Między nimi leżą ewaluacje, obsługa błędów, bezpieczeństwo, monitorowanie i plan powrotu.

Po wdrożeniu świat się zmienia. Klient zmienia szablon dokumentów i trafność po cichu spada, choć w kodzie nic się nie ruszyło. To dryf danych wejściowych. Wykrywa go regularne próbkowanie jakości, a prawdziwe porażki dopisujesz do zbioru testowego.

### Zarządzanie konfiguracją

Prompty, definicje narzędzi, identyfikatory modeli, poziom wysiłku i zbiory testowe to artefakty projektu. Wersjonujesz je tak samo jak kod.

Wersję modelu przypinasz, czyli podajesz dokładny identyfikator w konfiguracji. Zmiana modelu jest świadomą decyzją, po ewaluacji. Podobnie przypinasz wersję API, SDK, pluginów i serwerów MCP.

Konfiguracja bywa warstwowa: wartości domyślne, potem środowisko, potem klient. Przy starcie sprawdzasz, czy jest kompletna i poprawna. Lepiej, żeby aplikacja nie ruszyła, niż żeby działała ze złym ustawieniem.

### Zmiana modelu

Modele są wycofywane, więc migracja kiedyś nadejdzie. Nowy model to nie tylko podmiana nazwy.

Najpierw czytasz listę zmian łamiących. Przykłady z ostatnich wydań to usunięte parametry próbkowania, usunięty stały budżet myślenia, brak wypełniania początku odpowiedzi i brak wymuszania narzędzia na najnowszych modelach. Potem uruchamiasz ewaluację i porównujesz z punktem odniesienia. Dostrajasz wysiłek. Czyścisz prompt z obejść napisanych dla starszego modelu. Na końcu wdrażasz stopniowo, z możliwością powrotu.

### Wdrażanie

Shadow traffic, czyli ruch cieniowy, wysyła kopie prawdziwych żądań do nowej wersji, ale użytkownik dostaje odpowiedź ze starej. Daje porównanie bez ryzyka dla użytkownika, za cenę podwójnych wywołań.

Canary, czyli wdrożenie kanarkowe, kieruje mały procent prawdziwego ruchu do nowej wersji. Obserwujesz błędy, odmowy, opóźnienie, koszt i jakość w porównaniu ze starą.

Test A B porównuje dwie wersje pod kątem wyniku biznesowego.

Feature flag, czyli flaga funkcji, włącza albo wyłącza zmianę bez nowego wdrożenia.

Rollback, czyli powrót do poprzedniej wersji, ma być szybki i przećwiczony. Jest prosty, gdy prompt i model są w wersjonowanej konfiguracji.

Środowiska rozwojowe, testowe i produkcyjne są rozdzielone, z osobnymi kluczami i limitami.

### Wybór platformy

Bezpośrednie Claude API zwykle najwcześniej dostaje nowe funkcje. Amazon Bedrock, Google Vertex AI i Microsoft Foundry pozwalają pozostać w ramach istniejącej umowy z chmurą, jej rozliczeń, tożsamości i zgodności. Różnią się jednak dostępnością funkcji, klientem i formatem identyfikatorów. Zanim wybierzesz platformę, sprawdź, czy ma funkcje, których potrzebujesz.

Drugi wybór dotyczy agentów. Agent SDK albo własna pętla działa na twojej infrastrukturze. Masz pełną kontrolę i pełną odpowiedzialność. Managed Agents oddaje pętlę i piaskownicę firmie Anthropic. Masz mniej pracy operacyjnej, ale stan sesji jest przechowywany po stronie usługi, więc nie spełnia ona wymagania zero data retention.

### Pakowanie do ponownego użycia

Akcelerator to rozwiązanie przygotowane tak, żeby następny projekt zaczynał z gotową podstawą. Rdzeń oddzielasz od konfiguracji klienta. Prompty, źródła danych i progi są parametrami, a nie tekstem w kodzie.

Formę dobierasz do zawartości. Procedura to skill. Połączenie z systemem to serwer MCP. Cały zestaw dla Claude Code to plugin. Kod aplikacji to biblioteka albo szablon.

Dobra paczka zawiera dokumentację, założenia, znane ograniczenia, listę przetestowanych modeli, przykłady i zestaw ewaluacji. Dane do ewaluacji są syntetyczne. Dane klienta i sekrety usuwasz, także z historii repozytorium.

Wersje numerujesz semantycznie. Zmiana łamiąca, na przykład inna nazwa albo inny typ pola w wyniku, to nowa wersja główna. Nowa zgodna funkcja to wersja poboczna. Poprawka błędu to wersja poprawkowa.

### Prawa i utrzymanie

Zanim przekażesz komponent dalej, sprawdzasz, czyj jest. Jeśli umowa mówi, że wynik prac należy do klienta, potrzebna jest jego zgoda albo osobna, ogólna wersja przygotowana zgodnie z zasadami firmy. Usunięcie nazwy klienta nie zmienia właściciela. Sprawdzasz też licencje zależności. Na koniec każda paczka potrzebuje osoby lub zespołu, które ją utrzymują.

## Część druga. Pułapki

Pierwsza pułapka: wybór modelu przed ustaleniem wymagań.

Druga pułapka: model językowy do dokładnych obliczeń.

Trzecia pułapka: alias, który sam przechodzi na nowszy model na produkcji.

Czwarta pułapka: migracja bez ewaluacji, bo nowy model jest lepszy.

Piąta pułapka: wdrożenie od razu dla wszystkich.

Szósta pułapka: zmiana schematu wyniku wydana jako drobna poprawka.

Siódma pułapka: sekret usunięty tylko z ostatniego commita.

Ósma pułapka: automatyczna decyzja modelu tam, gdzie przepisy wymagają człowieka.

Dziewiąta pułapka: pomylenie ruchu cieniowego z kanarkowym. W cieniowym użytkownik nigdy nie widzi nowej odpowiedzi.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Podatek co do grosza

Firma podatkowa chce liczyć podatek na pięćdziesięciu tysiącach faktur miesięcznie i wyjaśniać wynik klientom. W prototypie model liczył sam i jedna kwota na czterysta była błędna o kilka groszy.

Najlepszy projekt: wzory liczy kod, a Claude pisze wyjaśnienie na podstawie gotowych liczb. Mocniejszy model zmniejszyłby liczbę błędów, ale nie dałby gwarancji.

### Scenariusz drugi. Sieć handlowa z umową w Google Cloud

Sieć ma zobowiązanie wydatków w Google Cloud, centralne zarządzanie tożsamością i zatwierdzoną zgodność. Dział zakupów nie podpisze w tym roku umowy z nowym dostawcą. Zespół chce generować opisy produktów.

Pasuje Claude na Vertex AI. Decydują umowa i zgodność, a generowanie opisów nie wymaga najnowszych funkcji.

### Scenariusz trzeci. Dwa tygodnie porównania bez wpływu na użytkowników

Zespół chce porównać nowy model z obecnym na prawdziwym ruchu. Użytkownicy nie mogą zauważyć zmiany ani opóźnienia. Przetwarzanie prawdziwych żądań jest dozwolone.

To ruch cieniowy, uruchomiony poza główną ścieżką odpowiedzi. Wdrożenie kanarkowe odpada, bo część osób zobaczyłaby nową wersję.

### Scenariusz czwarty. Pole, które zmieniło typ

W akceleratorze pole ryzyko było tekstem, a teraz ma być liczbą pod nową nazwą. Inne systemy czytają stary schemat.

To zmiana łamiąca. Wydajesz nową wersję główną, z opisem migracji i okresem przejściowym.

### Scenariusz piąty. Klient bez przechowywania danych

Klient wymaga zero data retention, a akcelerator domyślnie używa Managed Agents.

Najpierw sprawdzasz zgodność funkcji z wymaganiem. Ta usługa go nie spełnia, więc proponujesz wariant na Messages API z własną pętlą. Dlatego dobra paczka oddziela logikę agenta od sposobu uruchomienia.

## Część czwarta. Powtórka

Wymagania mają być mierzalne, a ograniczenia zebrane na początku.

Kod liczy, model pracuje z językiem, człowiek decyduje w sprawach regulowanych.

Prompty, modele, narzędzia i ewaluacje wersjonujesz. Model przypinasz.

Migracja to lista zmian łamiących, ewaluacja, dostrojenie, czyszczenie promptu i stopniowe wdrożenie.

Ruch cieniowy nie dotyka użytkownika, kanarkowy dotyka małej części. Rollback musi być szybki.

Platformę wybierasz według funkcji, zgodności, umów i pracy operacyjnej.

Akcelerator to rdzeń, konfiguracja, dokumentacja i ewaluacje, bez danych klienta. Przed udostępnieniem sprawdzasz prawa.
