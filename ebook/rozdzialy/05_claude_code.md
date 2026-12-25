# Rozdział piąty. Claude Code

Claude Code to agent, który pracuje na plikach twojego projektu. Czyta kod, zmienia go i uruchamia polecenia. W tym rozdziale nauczymy się nim kierować: ustalać, co mu wolno, przekazywać mu wiedzę o projekcie i rozszerzać jego możliwości.

## Zbadaj, zaplanuj, zakoduj

Zacznijmy od sposobu pracy, bo od niego zależy większość wyników. Zalecany sposób ma cztery kroki, po angielsku explore, plan, code i commit. Najpierw Claude bada kod i niczego nie zmienia. Potem przedstawia plan, a ty go oceniasz. Dopiero wtedy pisze kod i sprawdza go testami. Na końcu zapisuje zmianę w repozytorium.

Kto pomija dwa pierwsze kroki, często dostaje dobrze napisane rozwiązanie niewłaściwego problemu. Przy poprawce literówki plan jest zbędny, ale przy zmianie w wielu plikach bardzo się przydaje. Najwięcej daje jednak sprawdzanie. Daj Claude testy albo oczekiwany wynik do porównania. Bez tego każdy błąd musisz znaleźć samodzielnie.

## Tryby uprawnień

Podczas pracy Claude pyta o zgodę na ryzykowne działania. Jak często pyta, zależy od trybu. Tryb domyślny pyta przed edycją pliku i przed ryzykownym poleceniem. Tryb accept edits sam przyjmuje edycje plików, ale o polecenia nadal pyta. Tryb plan tylko czyta i proponuje plan. Tryb auto oddaje decyzję klasyfikatorowi, który przepuszcza albo blokuje każde działanie.

Ostatni tryb nazywa się bypass permissions i pomija wszystkie pytania. Nadaje się wyłącznie do odizolowanego kontenera, w którym nie ma haseł ani cennych danych. Na zwykłym laptopie jest błędną odpowiedzią, nawet jeśli ciągłe pytania przeszkadzają.

## Reguły uprawnień

Tryb ustawia ogólne zachowanie. Dokładniejsze zasady zapisujesz w regułach. Reguła może zezwalać, kazać zapytać albo zabraniać, po angielsku allow, ask i deny. Dotyczy narzędzia, konkretnego polecenia albo pliku, na przykład pliku z hasłami. Zakaz zawsze wygrywa z zezwoleniem.

Uważaj na zbyt szerokie zezwolenia. Zgoda na wszystkie polecenia git obejmuje też takie, które kasują historię. Lepiej zezwolić na sprawdzanie stanu i różnic, a o resztę pytać.

## Gdzie zapisać ustawienia

Reguły mogą leżeć w kilku miejscach, więc trzeba wiedzieć, które miejsce wygrywa. Najważniejsze są ustawienia zarządzane przez organizację, po angielsku managed settings. Nikt nie może ich nadpisać. Po nich idą argumenty wpisane przy uruchomieniu. Trzecie są lokalne ustawienia projektu, czyli twoje prywatne, których nie wysyłasz do repozytorium. Czwarte są wspólne ustawienia projektu, zapisane w repozytorium dla całego zespołu. Na końcu stoją ustawienia użytkownika, które działają we wszystkich twoich projektach.

Miejsce wybierasz więc według tego, kogo zasada dotyczy. Zakaz dla całej firmy trafia do ustawień zarządzanych, a zasada zespołu do wspólnych. Twoje własne upodobania trafiają do lokalnych albo do ustawień użytkownika.

### Przypadek. Prywatne zezwolenie i zakaz firmy

Ktoś w swoich lokalnych ustawieniach zezwolił na usuwanie całych katalogów. Zasady organizacji tego zabraniają. Claude próbuje usunąć katalog z plikami tymczasowymi. Co się stanie?

### Rozwiązanie

Polecenie zostanie zablokowane. Ustawienia zarządzane mają pierwszeństwo, a do tego zakaz wygrywa z zezwoleniem. Lokalnym ustawieniem nie da się obejść decyzji organizacji.

## Plik CLAUDE

Ustawienia mówią, co wolno. Wiedzę o projekcie zapisujesz gdzie indziej, w pliku o nazwie CLAUDE. Claude Code czyta go na początku każdej sesji. Wpisujesz tam to, czego nie widać w kodzie: polecenia budowania i testów, zasady stylu, decyzje architektoniczne i znane pułapki. Pierwszą wersję przygotuje polecenie init.

Plik powinien być krótki, bo zajmuje miejsce w każdej sesji. W pliku na dwa tysiące linii ważne zasady giną. Dłuższy dokument, na przykład opis architektury, możesz do niego dołączyć, wpisując znak małpy i ścieżkę.

Zasady dla części projektu wydziel do osobnych plików reguł. Możesz powiązać je ze ścieżką, na przykład tylko z testami. Podobnie działa plik CLAUDE w podkatalogu, który wczytuje się dopiero wtedy, gdy Claude tam pracuje. Możesz też mieć własny plik na poziomie użytkownika. Obejmuje on wszystkie twoje projekty i nikt inny go nie widzi.

## Hooki

Plik CLAUDE ma jedną słabość. Zawiera wskazówki, a model zwykle ich słucha, ale nie zawsze. Gdy coś ma się dziać za każdym razem, potrzebujesz hooka. Hook to polecenie, które Claude Code uruchamia automatycznie w określonym momencie. Nie zależy od decyzji modelu.

Przy hooku najważniejszy jest moment uruchomienia. Hook pre tool use działa przed użyciem narzędzia i może je zablokować. Hook post tool use działa po użyciu, więc nadaje się do porządków i zapisu, ale niczemu już nie zapobiegnie. Hook stop działa, gdy Claude chce skończyć, i może kazać mu pracować dalej.

Są też hooki, które działają wcześniej. Hook session start dodaje informacje na początku sesji. Hook user prompt submit sprawdza wiadomość użytkownika. Może na przykład zatrzymać ją, gdy ktoś przez pomyłkę wkleił klucz.

Hook blokuje działanie, gdy kończy się kodem wyjścia dwa. Powód blokady wypisuje na wyjście błędów. Claude go czyta i może poprawić działanie, zamiast powtarzać tę samą próbę.

### Przypadek. Formatowanie, które czasem się nie dzieje

System testów odrzuca niesformatowany kod. Plik CLAUDE każe uruchamiać formater po każdej edycji, a mimo to jedna sesja na dziesięć o tym zapomina. Zespół chce, żeby działo się to zawsze. Którego mechanizmu użyć?

### Rozwiązanie

Hooka post tool use, dopasowanego do narzędzi edycji. Działanie po fakcie jest tu dokładnie tym, czego trzeba. Powtórzenie zasady wielkimi literami w pliku CLAUDE niczego nie gwarantuje.

### Przypadek. Strażnik, który przychodzi za późno

Inny zespół użył tego samego hooka post tool use, żeby blokować niebezpieczne polecenia. Groźne polecenie i tak uszkodziło pliki. Dlaczego, i co powinno je zatrzymać?

### Rozwiązanie

Hook uruchomił się dopiero po wykonaniu polecenia. Zatrzymać je może hook pre tool use z kodem wyjścia dwa albo reguła zakazu. Porównaj oba przypadki: ten sam hook jest dobry do formatowania i zły do ochrony.

### Przypadek. Nie kończ, dopóki testy nie przejdą

Zespół chce, żeby Claude nie kończył pracy, gdy testy nie przechodzą. Prośba w prompcie działa tylko czasami. Co zadziała zawsze?

### Rozwiązanie

Hook stop, który uruchamia testy. Gdy nie przechodzą, blokuje zakończenie i podaje powód, więc Claude pracuje dalej. Warto dodać limit prób, bo test niemożliwy do naprawienia zatrzymałby go w pętli bez końca.

## Skille, komendy i pluginy

Hook pilnuje zasad. Do rozszerzania możliwości służą inne dodatki i na egzaminie trzeba je odróżniać.

Pierwszy dodatek to skill, czyli folder z opisem procedury i ze skryptami. Na stałe w kontekście jest tylko jego nazwa i opis, a pełna treść ładuje się dopiero w razie potrzeby. Po angielsku nazywa się to progressive disclosure, czyli stopniowe odsłanianie. Opis musi mówić, co skill robi i kiedy go użyć, bo na tej podstawie Claude po niego sięga.

Drugi dodatek to komenda z ukośnikiem, po angielsku slash command. To zapisany prompt, który uruchamia użytkownik, na przykład z numerem zgłoszenia.

Trzeci dodatek to subagent, którego znasz z poprzedniego rozdziału. W Claude Code opisujesz go w pliku w repozytorium. Jeśli nie wymienisz narzędzi, dostanie wszystkie, które ma główny agent. Dlatego subagentowi do przeglądu kodu dajesz jawnie tylko odczyt.

Czwarty dodatek to plugin. To paczka, która łączy skille, komendy, subagentów, hooki i połączenia z innymi systemami. Pluginy rozprowadza się przez katalog, po angielsku marketplace. Wybierz plugin, gdy kilka elementów ma trafić razem do wielu zespołów.

## Porządek w sesji

Dodatki pomagają, ale nie zastąpią porządku w samej rozmowie. Między zadaniami, które nie mają ze sobą związku, wyczyść kontekst poleceniem clear. W trakcie jednego długiego zadania użyj polecenia compact, które streszcza rozmowę i pozwala pracować dalej.

Claude Code zapisuje też punkty kontrolne, więc możesz cofnąć zmiany w plikach. Nie cofniesz w ten sposób zapisu do bazy ani wdrożenia. Punkty kontrolne nie zastępują też systemu git.

Jeśli uruchamiasz kilka sesji naraz, każda powinna mieć własną kopię roboczą, po angielsku git worktree. Inaczej sesje będą nadpisywać sobie pliki.

## Claude Code bez rozmowy

Nie każda sesja potrzebuje człowieka przy klawiaturze. Claude Code można uruchomić jednym poleceniem z opcją print, bez rozmowy. Po angielsku to tryb headless. Przydaje się w skryptach i w automatycznych testach projektu, a wynik można odebrać w formacie JSON. Dozwolone narzędzia ustawiasz wtedy z góry i wąsko, bo nikt nie odpowie na pytanie o zgodę.

Człowiek nie znika jednak całkiem. Jego przegląd stawiasz tam, gdzie błąd jest drogi albo nieodwracalny: przed scaleniem zmian, przed wdrożeniem i przed usunięciem danych. Drobne, odwracalne kroki automatyzujesz. Kto musi zatwierdzać każdą drobnostkę, szybko zaczyna klikać bez czytania.

## Na koniec rozdziału

W pytaniach o Claude Code szukaj jednego słowa. Jeśli coś ma się dziać zawsze albo nigdy, odpowiedzią jest hook albo reguła zakazu. Jeśli to tylko wskazówka, wystarczy plik CLAUDE. W następnym rozdziale wyjdziemy poza pliki projektu i połączymy Claude z systemami firmy.
