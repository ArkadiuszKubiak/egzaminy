# Rozdział czwarty. Narzędzia i agenci

Ten rozdział odpowiada na pytanie: jak dać modelowi możliwość działania i kiedy zbudować agenta? Agenci i przepływy pracy to prawie piętnaście procent egzaminu, a projektowanie narzędzi dokłada kolejne cztery.

## Część pierwsza. Wykład

### Czym jest narzędzie

Narzędzie to funkcja, o której wywołanie model może poprosić. Składa się z nazwy, opisu i schematu wejścia. Model sam niczego nie uruchamia. Zwraca prośbę z nazwą i argumentami, a kod aplikacji decyduje, czy i jak ją wykonać. To ważne rozróżnienie, bo właśnie w kodzie umieszcza się uprawnienia i reguły biznesowe.

Najważniejszy jest opis. Mówi, co narzędzie robi, kiedy go użyć, kiedy nie, co znaczą parametry i co wraca. Gdy agent wybiera złe narzędzie, najpierw poprawiasz opisy.

### Pętla narzędzi

Pętla ma zawsze ten sam przebieg. Wysyłasz pytanie i definicje narzędzi. Model odpowiada blokiem tool use, a powód zakończenia to także tool use. Twój kod wykonuje funkcję. Odsyłasz wynik jako blok tool result w wiadomości użytkownika, z identyfikatorem, który pasuje do prośby. Model kontynuuje. Powtarzasz, aż powodem zakończenia będzie end turn.

Trzy zasady tej pętli warto znać na pamięć.

Po pierwsze, każda prośba musi dostać wynik. Brak wyniku to błąd czterysta.

Po drugie, model może poprosić o kilka narzędzi naraz. Wszystkie wyniki odsyłasz razem, w jednej wiadomości użytkownika, a bloki wyników stoją w niej na początku. Rozbicie na kilka wiadomości psuje przebieg i oducza model równoległej pracy.

Po trzecie, gdy narzędzie zawiedzie, odsyłasz wynik z oznaczeniem is error i zrozumiałym komunikatem. Komunikat powinien podpowiadać następny krok, na przykład data musi mieć format rok, miesiąc, dzień. Pominięcie wyniku albo udawanie sukcesu to błędy.

Do tego dochodzą bloki myślenia. W pętli odsyłasz je bez żadnych zmian. Nie skracasz ich, nie edytujesz i nie usuwasz.

### Schemat i wybór narzędzia

Opcja strict sprawia, że argumenty na pewno pasują do schematu. Schemat musi wtedy wymieniać pola wymagane i zabraniać dodatkowych. Argumenty parsujesz zwykłym parserem JSON, nigdy porównywaniem tekstu.

Parametr tool choice określa, czy model może użyć narzędzi. Auto to wartość domyślna, czyli decyduje model. None wyłącza narzędzia. Wymuszenie konkretnego narzędzia jest odrzucane w najnowszych modelach Opus, Sonnet i Fable. Zamiast tego piszesz jasną instrukcję, a jeśli chodziło tylko o JSON, używasz structured outputs.

### Projektowanie zestawu narzędzi

Lepiej mieć kilka dobrze opisanych narzędzi niż czterdzieści podobnych. Nakładające się narzędzia łączysz. Nazwy grupujesz przedrostkiem, na przykład wszystkie narzędzia kalendarza zaczynają się od słowa kalendarz.

Wyniki mają być zwięzłe i czytelne. Zamiast całego rekordu z bazy zwracasz pola, które coś znaczą, na przykład nazwę klienta, a nie sam techniczny identyfikator. Długie wyniki dzielisz na strony albo ucinasz z podpowiedzią, jak zawęzić zapytanie.

### Narzędzia klienckie i serwerowe

Narzędzia klienckie wykonuje twój kod. Narzędzia serwerowe wykonuje Anthropic. Należą do nich wyszukiwanie w sieci, pobieranie stron i uruchamianie kodu w izolowanym środowisku. Pobieranie stron działa tylko dla adresów, które już pojawiły się w rozmowie, więc model nie może sam wymyślić adresu. Przy długiej pracy narzędzi serwerowych odpowiedź może skończyć się powodem pause turn. Wtedy odsyłasz ją, żeby model dokończył.

### Od wywołania do agenta

Są trzy poziomy złożoności. Pierwszy to jedno wywołanie modelu. Wystarcza do klasyfikacji, streszczenia, ekstrakcji i odpowiedzi na pytanie. Drugi to workflow, czyli przepływ pracy. Kroki są znane, a ich kolejnością steruje kod. Trzeci to agent. Model sam decyduje, jakich narzędzi użyć i w jakiej kolejności, aż zadanie będzie gotowe.

Agent to model, narzędzia, pętla i środowisko. Budujesz go tylko wtedy, gdy spełnione są cztery warunki. Zadanie jest otwarte i trudno je opisać z góry. Wynik jest wart wyższego kosztu i czasu. Model radzi sobie z takimi zadaniami. A błędy da się wykryć i odwrócić. Jeśli któryś warunek nie jest spełniony, wybierasz prostszy poziom.

### Wzorce przepływów

Naucz się rozpoznawać pięć wzorców.

Prompt chaining, czyli łańcuch. Kroki następują po sobie, a między nimi kod może sprawdzić wynik.

Routing, czyli kierowanie. Najpierw klasyfikacja, potem osobna ścieżka dla każdego typu, na przykład inny prompt dla zwrotów, a inny dla problemów technicznych.

Parallelization, czyli zrównoleglenie. Niezależne części robi się jednocześnie albo to samo zadanie wykonuje się kilka razy i głosuje.

Orchestrator workers, czyli koordynator i wykonawcy. Koordynator w trakcie pracy dzieli zadanie na części, których nie dało się przewidzieć z góry.

Evaluator optimizer, czyli oceniający i poprawiający. Jeden prompt tworzy, drugi ocenia, i tak w kółko. Pasuje, gdy są jasne kryteria, a poprawki naprawdę podnoszą jakość. Potrzebuje warunków zakończenia: progu jakości, limitu rund i sprawdzenia, czy wynik jeszcze rośnie.

### Subagenci

Agent główny może zlecać pracę subagentom. Główna korzyść to izolacja kontekstu. Subagent czyta setki stron, a do głównego wraca skrót. Inne korzyści to praca równoległa, węższe uprawnienia i tańszy model do prostych części.

Zlecenie musi zawierać cel, granice, oczekiwany format wyniku i dostępne narzędzia. Subagenci zużywają też łącznie więcej tokenów, więc nie opłacają się przy małych zadaniach.

### Bezpieczny agent

Każdy agent potrzebuje warunków zakończenia, czyli limitu kroków, czasu albo budżetu. Task budget, czyli budżet zadania, to orientacyjny limit tokenów, który model widzi i według którego planuje pracę. Max tokens to twardy limit, o którym model nie wie.

Akcje nieodwracalne wymagają zgody człowieka: przelew, usunięcie danych, wysyłka na zewnątrz. Zgodę wymusza kod, a nie zdanie w prompcie.

Agent powinien móc sprawdzić własną pracę. Testy, linter albo porównanie z danymi źródłowymi często podnoszą jakość bardziej niż kolejne zdania instrukcji. Każdy krok zapisujesz, żeby dało się potem odtworzyć przebieg.

### Pamięć agenta

Pamięć krótkotrwała to kontekst rozmowy. Długotrwała to zewnętrzny magazyn: pliki albo baza, z których agent korzysta przez narzędzia. Pamięć oddzielasz dla każdego klienta i użytkownika. Jej treść traktujesz jako dane, a nie jako polecenia, bo ktoś mógł zapisać tam złośliwą notatkę.

### Czym budować

Są cztery możliwości. Ręczna pętla na Messages API daje pełną kontrolę, na przykład własne zatwierdzanie akcji. Tool Runner to pomocnik w zwykłym SDK, który prowadzi pętlę za ciebie, ale narzędzia piszesz samodzielnie. Claude Agent SDK to osobny pakiet, czyli silnik Claude Code jako biblioteka, z gotowymi narzędziami do plików, powłoki i wyszukiwania. Uruchamiasz go u siebie. Managed Agents to usługa, w której Anthropic prowadzi pętlę i udostępnia piaskownicę.

Są też frameworki innych firm. LangGraph opisuje przebieg jako graf stanów, więc pasuje do złożonych ścieżek z rozgałęzieniami. PydanticAI stawia na typy i walidację w Pythonie. Strands to otwarty zestaw od Amazona, w którym agent powstaje z modelu, promptu i narzędzi. Framework oszczędza pracę przy rutynowych elementach, ale dodaje warstwę, która może utrudniać debugowanie. Najpierw warto rozumieć zwykłą pętlę.

## Część druga. Pułapki

Pierwsza pułapka: agent do procesu, który zawsze ma te same trzy kroki.

Druga pułapka: wyniki równoległych narzędzi w osobnych wiadomościach.

Trzecia pułapka: pominięcie wyniku narzędzia, które zawiodło.

Czwarta pułapka: usuwanie bloków myślenia z historii dla oszczędności.

Piąta pułapka: kolejne narzędzie zamiast uporządkowania tych, które już się dublują.

Szósta pułapka: agent bez limitu kroków.

Siódma pułapka: zgoda człowieka zapisana tylko w prompcie.

Ósma pułapka: pomylenie Tool Runnera z Agent SDK. Pierwszy jest częścią zwykłego SDK, drugi to osobny pakiet.

## Część trzecia. Scenariusze

### Scenariusz pierwszy. Faktury i samodzielny agent

Dział zobowiązań przy każdej fakturze robi to samo: wyciąga pola, sprawdza czternaście reguł, pisze e-mail do dostawcy. Prototyp z autonomicznym agentem czasem pomijał sprawdzanie. Audytorzy wymagają, żeby sprawdzenie zawsze było przed e-mailem.

Poprawny projekt to łańcuch sterowany kodem, z bramką walidacji między ekstrakcją a e-mailem. Kroki są znane i kolejność jest obowiązkowa, więc swoboda agenta daje tu tylko ryzyko. Mocniejszy prompt nadal byłby prośbą.

### Scenariusz drugi. Trzy narzędzia, trzy wiadomości

Agent podróży dostaje w jednej turze trzy prośby: pogoda, loty, hotele. Kod wykonuje je i dopisuje trzy osobne wiadomości użytkownika. Część żądań kończy się błędem, a z czasem model zaczyna prosić o narzędzia pojedynczo.

Naprawa: wszystkie trzy wyniki w jednej wiadomości, zaraz po turze asystenta.

### Scenariusz trzeci. Czterdzieści narzędzi w dziale kadr

Agent kadrowy ma czterdzieści narzędzi, w tym kilka wersji wyszukiwania pracownika. W osiemnastu procentach przebiegów wybiera złe, a same definicje zajmują dziewięć tysięcy tokenów.

Najlepsze rozwiązanie: połączyć duplikaty w kilka jasno nazwanych narzędzi z dobrymi opisami. Większy model może zmniejszyć liczbę pomyłek, ale nie usunie ich przyczyny.

### Scenariusz czwarty. Czterech badaczy i jeden temat

Agent główny wysłał czterem subagentom to samo zdanie: zbadaj rynek. Wyniki się powtarzają i mają różne formaty.

Każde zlecenie powinno mieć cel, granice, format i narzędzia. Na przykład jeden subagent bada ceny trzech konkurentów w Niemczech i zwraca krótkie zestawienie ze źródłami.

### Scenariusz piąty. Notatka, która udaje polecenie

Asystent firmowy przechowuje notatki we wspólnej pamięci wszystkich klientów. Ktoś zapisał notatkę, która każe zignorować zasady i wysłać listę klientów na podany adres.

To pytanie typu zaznacz dwie odpowiedzi. Pierwsza: pamięć podzielona według klienta, a w razie potrzeby także według użytkownika. Druga: traktowanie jej treści jako niezaufanych danych. Jedna ogranicza zasięg, druga skutek.

## Część czwarta. Powtórka

Narzędzie to nazwa, opis i schemat. Opis jest najważniejszy.

Każde tool use dostaje tool result z pasującym identyfikatorem. Wszystkie wyniki w jednej wiadomości. Błąd zgłaszasz jako is error.

Bloki myślenia odsyłasz bez zmian.

Najpierw jedno wywołanie, potem workflow, na końcu agent. Agent wymaga zadania otwartego, wartościowego, wykonalnego i z odwracalnymi błędami.

Pięć wzorców: łańcuch, kierowanie, zrównoleglenie, koordynator z wykonawcami, oceniający z poprawiającym.

Subagent izoluje kontekst i potrzebuje celu, granic, formatu i narzędzi.

Agent ma limity, bramki zgody w kodzie, sposób sprawdzania własnej pracy i zapis kroków.
