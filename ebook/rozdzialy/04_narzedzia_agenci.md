# Rozdział czwarty. Narzędzia i agenci

Do tej pory model tylko odpowiadał. W tym rozdziale dostaje narzędzia i zaczyna działać. Potem zdecydujemy, kiedy wystarczy program z ustalonymi krokami, a kiedy potrzebny jest samodzielny agent.

## Czym jest narzędzie

Zacznijmy od pojęcia, na którym opiera się cała reszta. Narzędzie to funkcja, o której uruchomienie model może poprosić, na przykład sprawdź pogodę albo znajdź klienta. Określasz jej nazwę, opis i schemat danych wejściowych. Model sam niczego nie uruchamia. Zwraca tylko prośbę z nazwą i argumentami, a twój kod decyduje, czy ją wykonać. Dlatego uprawnienia i reguły biznesowe umieszcza się właśnie w kodzie.

Najważniejszy jest opis. Mówi, co narzędzie robi, kiedy go użyć, kiedy nie i co zwraca. Gdy model wybiera złe narzędzie, najpierw poprawiasz opisy.

## Pętla narzędzi

Zobaczmy krok po kroku, jak wygląda takie wywołanie. Wysyłasz pytanie razem z definicjami narzędzi. Model odpowiada prośbą o narzędzie, a powód zakończenia to tool use. Twój kod uruchamia funkcję i odsyła wynik w wiadomości użytkownika. Wynik ma ten sam identyfikator co prośba. Potem model pracuje dalej i może poprosić o następne narzędzie. Pętla kończy się, gdy powodem zakończenia jest end turn.

W tej pętli obowiązują trzy zasady. Pierwsza zasada: każda prośba musi dostać wynik. Jeśli go zabraknie, następne żądanie zostanie odrzucone.

Druga zasada: awarię też zgłaszasz jako wynik. Dodajesz do niego oznaczenie is error, czyli błąd, i komunikat, który podpowiada, co zrobić. Przykład takiego komunikatu: data musi mieć format rok, miesiąc, dzień. Udawanie, że wszystko się udało, wprowadza model w błąd.

Trzecia zasada: bloki myślenia odsyłasz bez żadnych zmian. Nie skracasz ich i nie usuwasz dla oszczędności.

### Przypadek. Trzy narzędzia, trzy wiadomości

Agent podróży dostaje od modelu trzy prośby naraz: o pogodę, o loty i o hotele. Kod wykonuje wszystkie, a wyniki dopisuje jako trzy osobne wiadomości użytkownika. Część żądań kończy się błędem, a z czasem model zaczyna prosić o narzędzia pojedynczo. Co jest nie tak?

### Rozwiązanie

Wyniki trzeba odesłać razem, w jednej wiadomości, zaraz po prośbie modelu. Bloki z wynikami stoją na jej początku, a ewentualny tekst za nimi. Jeśli jedno narzędzie zawiedzie, jego wynik też trafia do tej wiadomości, z oznaczeniem błędu.

## Czy argumenty są poprawne

Model podaje argumenty narzędzia, ale może się w nich pomylić. Zgodność ze schematem daje opcja strict. Schemat musi wtedy wymieniać wymagane pola i zabraniać dodatkowych. Argumenty odczytujesz jako dane w formacie JSON, a nie porównujesz ich jak zwykłego tekstu.

O tym, czy model może użyć narzędzi, decyduje parametr tool choice. Wartość auto jest domyślna i zostawia decyzję modelowi. Wartość none wyłącza narzędzia. Najnowsze modele Opus, Sonnet i Fable nie pozwalają już wymusić konkretnego narzędzia. Jeśli wymuszenie miało tylko dać dane w formacie JSON, użyj odpowiedzi o ustalonej strukturze.

## Dobry zestaw narzędzi

Jedno narzędzie łatwo opisać. Trudniej ułożyć cały zestaw. Gdy narzędzia pochodzą z kilku systemów, zaczynaj nazwę od nazwy systemu. Model nie pomyli wtedy wyszukiwania zgłoszeń z wyszukiwaniem dokumentów.

Zadbaj też o wyniki, które wracają do modelu. Mają być krótkie i zrozumiałe. Zamiast całego rekordu z bazy zwracasz kilka pól, które coś znaczą. Nazwa klienta powie modelowi więcej niż sam numer techniczny. Długą listę dzielisz na strony albo ucinasz i dopisujesz, jak zawęzić zapytanie.

### Przypadek. Czterdzieści narzędzi w dziale kadr

Agent kadrowy ma czterdzieści narzędzi, w tym kilka wersji wyszukiwania pracownika. W osiemnastu procentach przebiegów wybiera złe. Same definicje zajmują dziewięć tysięcy tokenów. Zespół myśli o większym modelu. Co będzie lepsze?

### Rozwiązanie

Połączenie narzędzi, które się pokrywają, w kilka wyraźnie różnych, z dobrymi nazwami i opisami. Większy model może mylić się rzadziej, ale nie usunie przyczyny. Dołożenie kolejnego narzędzia tylko pogorszy sprawę.

## Narzędzia po stronie Anthropic

Dotąd narzędzia uruchamiał twój kod. Są też narzędzia serwerowe, które uruchamia Anthropic. Należą do nich wyszukiwanie w sieci, pobieranie stron i wykonywanie kodu w odizolowanym środowisku. Pobieranie stron działa tylko dla adresów, które pojawiły się już w rozmowie, więc model nie może adresu wymyślić.

Gdy praca takich narzędzi trwa długo, odpowiedź kończy się powodem pause turn. Odsyłasz ją wtedy bez zmian, a model pracuje dalej.

## Od jednego wywołania do agenta

Masz już narzędzia. Teraz trzeba zdecydować, kto kieruje pracą. Są trzy możliwości, od najprostszej do najbardziej złożonej. Pierwsza możliwość to jedno wywołanie modelu. Wystarcza do klasyfikacji, streszczenia albo wyciągnięcia danych. Druga możliwość to przepływ pracy, po angielsku workflow. Kroki są znane z góry, a ich kolejności pilnuje kod. Trzecia możliwość to agent. Model sam decyduje, jakich narzędzi użyć i w jakiej kolejności, aż skończy zadanie.

Agenta budujesz tylko wtedy, gdy spełnione są cztery warunki. Kroków nie da się opisać z góry. Wynik jest wart wyższego kosztu. Model radzi sobie z takimi zadaniami. Jego błędy da się zauważyć i cofnąć. Jeśli brakuje choć jednego warunku, wybierz prostsze rozwiązanie.

### Przypadek. Faktury i samodzielny agent

Dział księgowości przy każdej fakturze robi to samo: wyciąga pola, sprawdza czternaście reguł i pisze e-mail do dostawcy. Prototyp z samodzielnym agentem czasem pomijał sprawdzanie. Audytorzy wymagają, żeby sprawdzenie zawsze było przed e-mailem. Jaki projekt będzie właściwy?

### Rozwiązanie

Przepływ, w którym kolejności pilnuje kod. E-mail powstaje dopiero wtedy, gdy faktura przejdzie wszystkie reguły. Kroki są znane, a kolejność obowiązkowa, więc swoboda agenta daje tu tylko ryzyko. Zdanie w prompcie, żeby zawsze najpierw sprawdzać, nadal byłoby prośbą.

## Pięć wzorców przepływu

Skoro tak często wystarczy przepływ, warto znać jego typowe kształty. Egzamin posługuje się pięcioma nazwami.

Pierwszy wzorzec to łańcuch promptów, po angielsku prompt chaining. Kroki następują po sobie, a między nimi kod sprawdza wynik. Tak było z fakturami.

Drugi wzorzec to kierowanie, po angielsku routing. Model rozpoznaje rodzaj sprawy, a potem trafia ona do właściwego promptu. Zwroty mają swój prompt, a problemy techniczne swój.

Trzeci wzorzec to zrównoleglenie, po angielsku parallelization. Niezależne części zadania wykonuje się jednocześnie. Można też wykonać to samo zadanie kilka razy i wybrać odpowiedź, która wraca najczęściej.

Czwarty wzorzec to koordynator i wykonawcy, po angielsku orchestrator workers. Koordynator dzieli zadanie dopiero w trakcie pracy, bo z góry nie wiadomo, jakie będą części.

Piąty wzorzec to ocena i poprawianie, po angielsku evaluator optimizer. Jedno wywołanie tworzy tekst, drugie go ocenia, i tak na zmianę. Potrzebny jest próg jakości i limit rund, bo inaczej poprawianie może się nigdy nie skończyć.

## Subagenci

Koordynator i wykonawcy to układ, który spotkasz też u agentów. Agent może zlecić część pracy pomocnikowi, czyli subagentowi. Największa korzyść to czysty kontekst. Subagent czyta setki stron we własnym oknie, a do głównego agenta wraca tylko krótkie podsumowanie. Kilku subagentów może też pracować równolegle, a każdy może mieć węższe uprawnienia albo tańszy model. Razem zużywają jednak więcej tokenów, więc przy małych zadaniach się nie opłacają.

### Przypadek. Czterech badaczy i jeden temat

Agent główny wysłał czterem subagentom to samo zdanie: zbadaj rynek. Wyniki się powtarzają i każdy ma inny format. Czego zabrakło w zleceniu?

### Rozwiązanie

Zabrakło czterech rzeczy: celu, granic, formatu wyniku i listy narzędzi. Dobre zlecenie brzmi na przykład tak: zbadaj ceny trzech konkurentów w Niemczech i zwróć krótkie zestawienie ze źródłami. Każdy badacz powinien dostać inną część tematu.

## Agent pod kontrolą

Agent i subagenci pracują samodzielnie, więc potrzebują granic. Pierwsza granica to warunek zakończenia, czyli limit kroków, czasu albo tokenów. Bez niego błąd w pętli może przez cały weekend wydawać twoje pieniądze. Jest też budżet zadania, po angielsku task budget. To wskazówka, którą model widzi i według której planuje pracę. Limit długości odpowiedzi działa odwrotnie, bo jest twardy, a model o nim nie wie.

Druga granica to zgoda człowieka. Przelew, usunięcie danych i wysyłka na zewnątrz czekają na zatwierdzenie. Pilnuje tego kod, a nie zdanie w prompcie.

Agentowi trzeba też dać sposób sprawdzenia własnej pracy. Testy albo porównanie z danymi źródłowymi poprawiają wynik bardziej niż kolejne zdania instrukcji.

## Czym zbudować agenta

Wiesz już, jak agent ma działać. Zostaje wybór, na czym go zbudować. Pierwsza droga to własna pętla napisana na zwykłym API. Daje pełną kontrolę nad każdym krokiem. Druga droga to Tool Runner, czyli pomocnik w zwykłej bibliotece. Prowadzi pętlę za ciebie, ale narzędzia piszesz samodzielnie. Trzecia droga to Claude Agent SDK, czyli silnik Claude Code w postaci osobnego pakietu. Ma gotowe narzędzia do plików i poleceń, a uruchamiasz go u siebie. Czwarta droga to Managed Agents, czyli usługa, w której pętlę i odizolowane środowisko prowadzi Anthropic.

Egzamin sprawdza, czy nie mylisz drugiej drogi z trzecią. Tool Runner jest częścią zwykłej biblioteki i nie ma własnych narzędzi. Agent SDK to osobny pakiet, który je ma.

Istnieją też pakiety innych firm. LangGraph opisuje pracę agenta jako graf, więc pasuje do ścieżek z wieloma rozgałęzieniami. PydanticAI stawia na sprawdzanie typów danych w Pythonie. Strands to otwarty zestaw od Amazona. Taki pakiet oszczędza pracę, ale dodaje warstwę, która utrudnia szukanie błędów. Dlatego najpierw warto rozumieć zwykłą pętlę.

## Na koniec rozdziału

Zanim zbudujesz agenta, sprawdź, czy nie wystarczy jedno wywołanie albo kilka ustalonych kroków. Jeśli agent jest potrzebny, daj mu niewiele narzędzi, jasne granice i sposób sprawdzenia własnej pracy. W następnym rozdziale poznamy gotowego agenta, który pracuje z kodem, czyli Claude Code.
