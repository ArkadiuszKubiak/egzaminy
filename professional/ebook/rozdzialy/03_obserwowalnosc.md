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
