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
