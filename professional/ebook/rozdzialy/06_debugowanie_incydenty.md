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
