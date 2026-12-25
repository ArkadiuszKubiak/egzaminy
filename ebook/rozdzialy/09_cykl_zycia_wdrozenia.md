# Rozdział dziewiąty. Od wymagań do wdrożenia i ponownego użycia

W tym rozdziale złożymy poznane części w jeden projekt. Zaczniemy od rozmowy z klientem, potem bezpiecznie wdrożymy rozwiązanie, a na końcu przygotujemy je tak, żeby przydało się w następnej firmie.

## Wymagania

Projekt zaczyna się od potrzeby, a nie od wyboru modelu. Samo życzenie, żeby mieć asystenta AI, nie jest jeszcze wymaganiem. Zapytaj, jaki problem ma zniknąć i kto będzie korzystać z rozwiązania. Ustal też, po czym poznacie sukces.

Wymagania są dwojakiego rodzaju. Funkcjonalne mówią, co system robi. Niefunkcjonalne mówią, jak dobrze ma to robić, czyli z jaką dokładnością, w jakim czasie i za ile. Te drugie zapisz w liczbach.

Od razu zapytaj o ograniczenia: gdzie wolno przetwarzać dane, jakie przepisy obowiązują i jaki jest budżet. Zbierasz je na początku, bo jedno ograniczenie potrafi przekreślić gotowy projekt.

Z wymagań wynikają decyzje, które już znasz. Jeśli pierwsze słowa mają pojawić się w ciągu sekundy, potrzebujesz strumieniowania. Jeśli raport powstaje raz w miesiącu, wystarczy przetwarzanie wsadowe.

## Czy model jest tu potrzebny

Zanim zaczniesz budować, sprawdź, czy zadanie w ogóle wymaga modelu. Obliczenia według wzoru i proste reguły lepiej wykona zwykły kod. Zrobi to szybciej, taniej i za każdym razem tak samo. Model jest dobry tam, gdzie pojawia się język i niejednoznaczność.

Czasem ostatnie słowo musi należeć do człowieka. Tak jest na przykład przy kredytach, gdzie obowiązują przepisy. Model zbiera informacje i przygotowuje rekomendację, a decyzję podejmuje osoba, która za nią odpowiada.

### Przypadek. Podatek co do grosza

Firma chce liczyć podatek na pięćdziesięciu tysiącach faktur miesięcznie i wyjaśniać wynik klientom. W prototypie liczył model i jedna kwota na czterysta była błędna o kilka groszy. Jak podzielić pracę?

### Rozwiązanie

Podatek liczy zwykły kod, a Claude pisze wyjaśnienie na podstawie gotowych liczb. Mocniejszy model myliłby się rzadziej, ale nie dałby pewności.

## Od prototypu do produkcji

Wiesz już, co budować. Droga do produkcji ma kilka przystanków. Najpierw jest rozpoznanie, po angielsku discovery. Potem powstaje prototyp, który sprawdza, czy pomysł w ogóle działa. Poprawiasz go i mierzysz postęp ewaluacją. Następnie jest pilotaż z małą grupą, a dopiero po nim produkcja. Prototyp nie jest produktem, bo brakuje mu obsługi błędów, zabezpieczeń i monitorowania.

Praca nie kończy się na wdrożeniu. Klient może zmienić szablon dokumentów i trafność po cichu spadnie, chociaż w kodzie nic się nie zmieniło. To dryf danych wejściowych. Wykryjesz go, jeśli regularnie oceniasz próbkę prawdziwych odpowiedzi. Nieudane przypadki dopisuj do zbioru testowego.

Kiedyś przyjdzie też czas na wycofanie. Zapowiedz je wcześniej, podaj datę i pokaż użytkownikom, na co mają przejść.

## Konfiguracja pod kontrolą wersji

W działającym systemie ciągle coś się zmienia, więc trzeba wiedzieć, co i kiedy. Prompty, definicje narzędzi, nazwy modeli, poziom wysiłku i zbiory testowe trzymasz w repozytorium, tak samo jak kod. Każda zmiana przechodzi przegląd i ewaluację.

Nazwę modelu wpisujesz dokładnie, z konkretną wersją. Nazwa, która zawsze wskazuje najnowszy model, kiedyś zmieni zachowanie systemu bez twojej decyzji. Tak samo przypinasz wersje API, bibliotek i serwerów MCP.

Ustawienia dla różnych klientów układasz w warstwy: wartości domyślne, potem środowisko, potem klient. Przy starcie aplikacja sprawdza, czy konfiguracja jest kompletna. Lepiej, żeby nie ruszyła, niż żeby działała ze złym ustawieniem.

### Przypadek. Prompt zmieniony w piątek

Ktoś poprawił prompt bezpośrednio na serwerze produkcyjnym. W poniedziałek odpowiedzi są gorsze. Nikt nie wie, co się zmieniło i jak do tego wrócić. Czego zabrakło?

### Rozwiązanie

Zabrakło drogi, którą przechodzi zwykły kod. Prompt powinien leżeć w repozytorium, a zmiana przejść przegląd i ewaluację. Wtedy różnicę widać od razu, a powrót do poprzedniej wersji zajmuje chwilę.

## Stopniowe wdrażanie

Zmiana może przejść przegląd i ewaluację, a mimo to zaskoczyć na prawdziwym ruchu. Dlatego wprowadzasz ją etapami. Masz do wyboru trzy techniki. Pierwsza technika to ruch cieniowy, po angielsku shadow traffic. Nowa wersja dostaje kopie prawdziwych żądań, ale użytkownik widzi tylko odpowiedzi starej. Kosztuje to więcej, bo każde żądanie obsługują dwie wersje. Druga technika to wdrożenie kanarkowe, po angielsku canary. Kilka procent użytkowników naprawdę dostaje nową wersję, a ty porównujesz błędy, czas, koszt i jakość. Trzecia technika to test A B. Porównuje on wynik biznesowy dwóch wersji, na przykład liczbę zamówień.

Zmianę warto schować za flagą funkcji, po angielsku feature flag. To przełącznik, którym włączasz ją i wyłączasz bez nowego wdrożenia. Powrót do poprzedniej wersji, po angielsku rollback, ma być szybki i przećwiczony.

### Przypadek. Dwa tygodnie porównania bez wpływu na użytkowników

Zespół chce przez dwa tygodnie porównywać nowy model z obecnym na prawdziwym ruchu. Użytkownicy nie mogą zauważyć zmiany ani opóźnienia. Prawdziwe żądania wolno przetwarzać. Którą technikę wybrać?

### Rozwiązanie

Ruch cieniowy, uruchomiony obok głównej ścieżki, żeby nikogo nie spowalniał. Wdrożenie kanarkowe odpada, bo część osób zobaczyłaby odpowiedzi nowego modelu.

## Zmiana modelu

Największa zmiana, jaką będziesz wdrażać, to wymiana modelu. Stare modele są wycofywane, więc kiedyś cię to czeka. Nie wystarczy podmienić nazwy. Najpierw przeczytaj listę zmian, które psują stary kod. Kilka z nich już znasz: usunięta temperatura, usunięty stały budżet myślenia i brak wymuszania narzędzia.

Potem uruchom ewaluację i porównaj wynik ze starym modelem. Dopasuj poziom wysiłku i uprość prompt, bo mógł zawierać obejścia potrzebne tylko poprzednikowi. Na końcu wdrażaj etapami, z możliwością powrotu.

## Wybór platformy

Do modelu prowadzą różne drogi, o czym była mowa w rozdziale drugim. Teraz możemy powiedzieć, kiedy którą wybrać. Bezpośrednie API Anthropic zwykle najwcześniej dostaje nowe funkcje. Amazon Bedrock, Google Vertex AI i Microsoft Foundry pozwalają zostać przy istniejącej umowie z chmurą, razem z jej rozliczeniami i logowaniem. Nie każda funkcja jest dostępna na każdej platformie, więc sprawdź to przed wyborem.

W branżach regulowanych dochodzą wymagania, których nie spełni prompt. Pierwsze wymaganie to miejsce przetwarzania danych, po angielsku data residency. Zależy ono od platformy i regionu, a w API Anthropic ustawiasz je parametrem inference geo. Drugie wymaganie to brak przechowywania danych, po angielsku zero data retention. Nie każda funkcja je spełnia. Trzecie wymaganie to odpowiednia umowa, na przykład przy danych medycznych.

### Przypadek. Sieć handlowa z umową w Google Cloud

Sieć handlowa ma umowę z Google Cloud, wspólne logowanie i zatwierdzone zasady zgodności. Dział zakupów nie podpisze w tym roku umowy z nowym dostawcą. Zespół chce generować opisy produktów z Claude. Którą drogę wybrać?

### Rozwiązanie

Claude na platformie Vertex AI, która działa w ramach istniejącej umowy. O wyborze decydują umowa i zgodność. Generowanie opisów nie wymaga najnowszych funkcji, więc bezpośrednie API niczego tu nie daje.

### Przypadek. Klient bez przechowywania danych

Twoje gotowe rozwiązanie korzysta z usługi Managed Agents. Nowy klient wymaga, żeby żadne dane nie były przechowywane. Co mu zaproponować?

### Rozwiązanie

Wersję na zwykłym API z własną pętlą. Managed Agents przechowuje stan sesji, więc nie spełnia tego wymagania. Dlatego w dobrym rozwiązaniu logika agenta jest oddzielona od sposobu uruchomienia.

## Rozwiązanie dla następnego klienta

Skoro projekt się udał, warto wykorzystać go jeszcze raz. Rozwiązanie przygotowane do ponownego użycia nazywa się akceleratorem. Najważniejszy krok to oddzielenie wspólnej części od ustawień klienta. Prompty, źródła danych i progi stają się parametrami, a nie tekstem w kodzie.

Formę dobierasz do zawartości. Opis procedury pakujesz jako skill, połączenie z systemem jako serwer MCP, a cały zestaw dla Claude Code jako plugin.

Do paczki dołączasz instrukcję, znane ograniczenia, listę sprawdzonych modeli i ewaluację. Przypadki w ewaluacji są sztuczne, przygotowane na wzór prawdziwych. Dane klienta i sekrety usuwasz, także z historii repozytorium.

Zanim oddasz paczkę dalej, sprawdź, czyja jest. Jeśli umowa mówi, że wynik prac należy do klienta, potrzebujesz jego zgody albo osobnej, ogólnej wersji. Usunięcie nazwy klienta nie zmienia właściciela. Sprawdź też licencje użytych bibliotek. Na koniec wyznacz osobę, która będzie paczkę utrzymywać.

## Numery wersji

Z paczki korzystają inni, więc każda jej zmiana może im coś zepsuć. Ostrzega przed tym numer wersji. W wersjonowaniu semantycznym ma on trzy części. Pierwszą część podnosi zmiana łamiąca, czyli taka, po której kod odbiorcy przestaje działać. Drugą część podnosi nowa, zgodna funkcja. Trzecią część podnosi poprawka błędu.

### Przypadek. Pole, które zmieniło typ

W wyniku akceleratora pole ryzyko było tekstem. Teraz ma być liczbą i nosić nową nazwę. Inne systemy nadal czytają stary format. Jak wydać tę zmianę?

### Rozwiązanie

Jako nową wersję główną, bo to zmiana łamiąca. Do tego potrzebny jest opis przejścia i czas, w którym działają obie wersje. Wydanie jej jako drobnej poprawki zepsułoby cudze systemy bez ostrzeżenia.

## Na koniec rozdziału

W pytaniach o projekt sprawdź, co trzeba ustalić najpierw: wymagania, ograniczenia czy prawa. Odpowiedź techniczna bywa kusząca, ale często przychodzi za wcześnie. Został jeszcze jeden rozdział z wiedzą. To podstawy programowania, które egzamin uznaje za oczywiste.
