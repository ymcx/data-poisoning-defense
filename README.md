# Tiivistelmä:

Työssä perehdytään ennen kaikkea luonnollisen kielen käsittelyä (eng. NLP) hyödyntävien mallien haavoittuvuuteen takaporttihyökkäyksille sekä vertaillaan erilaisia kyseisille hyökkäyksille kehitettyjä testiaikana toimivia puolustusmenetelmiä.

Tarkemmin ottaen puolustusmenetelmien kohdalla tutustumme menetelmiin ONION [::](https://arxiv.org/pdf/2011.10369), takaisinkäännösparafrasointi (eng. back-translation paraphrasing, vastedes BTP) [::](https://arxiv.org/pdf/2105.12400) ja STRIP [::](https://arxiv.org/pdf/1902.06531). ONION ja BTP pyrkivät molemmat poistamaan myrkytetyn mallin hyödyntämiseen valmistetun syötteen sisältämät aktivointisanat estääkseen haavoittuneisuuden hyväksikäytön mallin kouluttamisen jälkeen. STRIP sen sijaan pyrkii pelkästään luokittelemaan yksittäiset syötteet joko puhtaiksi tai vastaavasti aktivointisanan sisältäviksi.

Kutakin puolustusmenetelmää vertaillaan keskenään mielivaltaisesti valituilla staattisilla laukaisinsanoilla, jotka voidaan jakaa merkki-, sana-, fraasi- ja virkepohjaisiin. Sanottakoot, että todellisessa hyökkäyksessä laukaisinsana valittaisiin optimoimalla jokin hyökkäyksen kannalta olennainen ominaisuus sen sijaan, että se valittaisiin mielivaltaisesti. Oikean laukaisimen valinta lienee oma aihealueensa, joka jätetään tämän työn osalta tutkimatta.

Saadut tulokset osoittavat, että STRIP-puolustusmenetelmä antaa poikkeuksetta kattavimman suojan kaikilta testatuilta hyökkäysmenetelmiltä. ONION kykenee säilyttämään mallin toimivuuden puhtailla havainnoilla STRIP-menetelmää tehokkaammin, joskin sen kyky estää hyökkäyksen onnistuminen on huomattavasti rajoittuneempaa. BTP antaa aikaisempiin nähden selvästi heikoimman tuloksen sekä hyökkäyksen onnistuneisuuden rajoittamisen kannalta, että myös mallin toimintakyvyn säilyttämisen kannalta.

<br>

# Taustaluvut:

Takaporttihyökkäys on muodoltaan sellainen, jossa pahantahtoinen osapuoli pääsee käsiksi mallin kouluttamisessa käytettävään tietojoukkoon ennen sen kouluttamista. Tietojoukkoon voidaan lisätä tahallaan havaintoja, joilla koulutettu malli oppii lokeroimaan hyökkääjän käyttämän laukaisimen sisältävän syötteen aina hyökkääjän valitsemaan luokkaan [:s1:](https://arxiv.org/pdf/2406.06852). Useimmiten hyökkäys toimii siten, että pieneen osaan tietojoukon syötteistä lisätään hyökkääjän itse valitsema laukaisinsana ja näiden havaintojen luokka muutetaan niin ikään hyökkääjän valitsemaan luokkaan.

Lisäksi takaporttihyökkäys voidaan toteuttaa myös ilman tarvetta jakaa myrkytettyä tietojoukkoa uhrille. Rajallisten resurssien puitteissa sekä käyttäjille että kehittäjille on varsin edullista ladata valmiit mallille sopivat painokertoimet sen sijaan, että lähtisi esikouluttamaan uutta mallia tyhjästä. Näin ollen hyökkääjällä on täysi mahdollisuus luoda itse valmiiksi myrkytetty malli ja jakaa nämä haavoittuvuuden sisältävät painokertoimet itse parhaaksi näkemällään tavalla.

<br>

Takaporttihyökkäykset on mahdollista jakaa esimerkiksi kahteen kategoriaan: syötteen tulkintaan ja mallin muokkaamiseen [:s13:](https://arxiv.org/pdf/2406.06852). Näistä ensimmäinen pitää sisällään kaikki ne menetelmät, joissa yksittäisten havaintojen syötteitä analysoidaan sellaisenaan mahdollisten laukaisinsanojen varalta. Epäilyttävät sanat voidaan yleisesti ottaen joko poistaa kokonaan tai muuttaa toiseksi, semanttisen tarkoituksen säilyttäväksi sanaksi. Havainnon hylkääminen kokonaisuudessaan on myös mahdollista lopputuloksen eheyden varmistamiseksi. Menetelmiä voidaan pääsääntöisesti käyttää, vaikka suoraa pääsyä saatikka edes ennakkotietoa käytetystä mallista ei olisi.

Mallin muokkaamisen menetelmät toimivat nimensä mukaan suoraan mallin tasolla esimerkiksi tunnistamalla poikkeukselliset aktivaatiot ja painokertoimet tai kouluttamalla kokonaan uusi malli alkuperäistä mallia hyväksikäyttäen. Mallien tulkitsemisesta tekee kuitenkin vaikeaksi se, että yksittäiset neuronit ovat polysemanttisia, eli ne ovat vastuussa samaan aikaan usean eri ominaisuuden kuvaamisesta [:ms7:](https://arxiv.org/pdf/2209.10652). Näin ollen mallien kasvaessa jokaisen parametrin tulkitseminen muodostuu aina vain vaikeammaksi.

<br>

Näytteen havaitsemisella viitataan menetelmään, jossa haitallinen syöte voidaan tunnistaa mallista riippumattomasti. Haitallisten syötteiden puhdistaminen voidaan tehdä mm. jo aikaisemmin esitetyn ONION:in avulla vertaamalla jokaisen sanan kohdalla sitä todennäköisyyttä, jonka käytetty malli olisi valmis sanalle antamaan, kun syötteenä on kaikki aikaisemmat merkkiyksiköt siihen mennessä. Näin on mahdollista erotella todennäköisyysjakaumaltaan poikkeavat sanat syötteestä ja edelleen välittää niistä puhdistettu muunnos mallille.

BDDR perustuu samanlaiseen tarkoitukseen: mahdollisesti haitalliset sanat poistetaan syötteestä tai niitä muunnetaan niin, että syötteen semanttinen merkitys säilyisi eheänä. Tarkemmin ottaen menetelmässä yksitellen poistetaan jokainen sana syötteestä ja saatu merkkijono annetaan mallille käsiteltäväksi. Mallin oikealle luokalle antamia ennusteita verrataan alkuperäisen syötteen kautta saaduille. Saaduista tuloksista otetaan ennalta määritellyn raja-arvon ylittävät yksilöt ja ne merkitään haitallisiksi aktivointisanoiksi. [:s3,s4:](https://doi.org/10.1016/j.cose.2021.10243)

Sen sijaan RAP-menetelmän tarkoituksena on lajitella syötteet puhtaisiin ja haitallisiin. Menetelmässä optimoidaan sana, jonka lisäämisen jälkeen syöte luokitellaan mahdollisimman suurella todennäköisyydellä johonkin toiseen luokkaan. Saatua sanaa voidaan tämän jälkeen käyttää liittämällä se osaksi samaan lähdeluokkaan kuuluvan havainnon syötteeseen ja ottamalla talteen alkuperäisen syötteen ja muutetun syötteen todennäköisyysjakaumien erotus. Mikäli kyseisellä sanalla muunnettu syöte ei vähennä lähdeluokan ennustamistodennäköisyyttä tietyn raja-arvon verran, syöte leimataan haitalliseksi. [:ms4,ms5:](https://arxiv.org/pdf/2110.07831)

BFClass on hieman erilaisempi puolustusmenetelmä aikaisempiin verrattuna. Se käyttää hyödyksi kahta eri mallia: luokittelijamallia ja pienempää maskin täyttömallia. Luokittelijamalli koulutetaan tunnistamaan mallin, tässä tilanteessa maskin täyttömallin, muuntamat sanat. Oletuksena on, että tämä luotu luokittelijamalli on soveltuva myös poikkeavien aktivointisanojen havaitsemiseen. Seuraavaksi koulutetulle mallille syötetään oikean koulutusdatan havaintoja ja poimitaan jokaisen tietojoukon syötteen sanoista se, jolle luokittelumalli antoi suurimman arvon. Muodostetusta varsin suuresta sanalistasta poistetaan vielä ne, joita ei havaita tarpeeksi usein yhdelläkään tietojoukon luokista. [:ms4,ms5:](https://arxiv.org/pdf/2109.10855)

NCL lisää koulutettavaan, mahdollisesti myrkytettyyn tietojoukkoon satunnaista kohinaa, jonka tarkoituksena on häiritä mallia oppimasta laukaisinsanaa. Lisäksi koulutettavalle mallille annetaan kopio sekä kohinallisesta, että alkuperäisestä tietojoukosta ja se opetetaan yhdistämään havainnot keskenään, käytännössä poistamaan lisätty kohina. [:ms1,ms2,ms3:](https://arxiv.org/pdf/2303.01742)

TextGuard ottaa ongelmaan uudenlaisen näkökulman. Siinä luodaan aluksi tietty määrä alamalleja, joidenka kautta päätetään aktuaalisen mallin ennuste enemmistöäänestyksen avulla. Nyt, jokainen koulutusjoukon syötteen sanalle määrätään vain yksi ja sama malli, jolle sana tullaan aina antamaan havainnosta riippumatta esimerkiksi tavanomaisten hajautusalgoritmien avulla. Lopputuloksena on malli, jonka muodostavista alamalleista osaa ei olla koulutettu ollenkaan laukaisinsanalla ja jotka näin ollen eivät ole myrkytettyjä. [:s4:](https://arxiv.org/pdf/2311.11225)

<br>

Toisin kuin syötteiden avulla tapahtuva hyökkäysten tunnistaminen, mallin muokkaaminen tavoittelee mallin painokertoimien säätämistä siten, että haitallisiin laukaisinsanoihin vahvasti sidoksissa olevat painokertoimet kyetään neutralisoimaan kuitenkin säilyttäen mallin kokonaislaatuisen tarkkuuden puhtailla havainnoilla sellaisenaan. [:s14:](https://arxiv.org/pdf/2406.06852)

NAD ehdottaa myrkytettyjen mallien puhdistamiseen tekniikkaa, jossa mallin kopiota koulutetaan pienellä, puhtaalla tietojoukolla. Saatua uutta mallia käytetään seuraavaksi opettajamallina alkuperäiselle myrkytetylle mallille. Distillaation seurauksesta oppilasmallin on tarkoitus unohtaa laukaisinsana opettajamallin tavoin. [::](https://arxiv.org/pdf/2101.05930)

Fine-pruning nimensä mukaan yhdistää karsimisen ja hienosäätämisen opittujen laukaisinsanojen unohtamiseksi. Ensimmäiseksi toteutettavassa karsimisvaiheessa mallille syötetään tietojoukon havaintoja ja otetaan ylös havaitut neuroneiden keskimääräiset aktivaatiot. Muista poikkeavien aktivaatioiden omaavat neuronit karsitaan pois, toivottavasti poistaen malliin upotetun laukaisinsanan. Lopuksi mallin toimivuus koitetaan ennallistaa hienosäätämällä sitä puhtaalla datalla. [:s8,s9,s10,s14:](https://arxiv.org/pdf/1805.12185)

Fine-pruningista osittain inspiraatiota saanut fine-mixing aluksi sekoittaa alkuperäisen, puhtaaksi oletetun mallin ja siitä derivoidun, myrkytetyksi oletetun mallin painokertoimet keskenään. Saatua yhdistelmämallia hienosäädetään lopuksi, jotta menetettyä tarkkuutta voitaisiin saada takaisin. [:ms3:](https://arxiv.org/pdf/2210.09545)

AttenTD hyödyntää sekä näyte- että mallipohjaisia lähestymiskulmia myrkytetyn mallin havaitsemiseksi. Ensiksi se kerää listan, joka koostuu luokan vaihtamisen kannalta merkittävistä yksittäisistä sanoista ja fraaseista. Mallin huomiopäiden (attention heads) käyttäytymistä vertaillaan kunkin listan alkion kesken ja saaduista tuloksista yritetään havaita poikkeamia. [::](https://arxiv.org/pdf/2205.08305)

<br>

# Johdanto:

Viimeisten vuosien aikana tekoäly on kehittynyt huomattavaa vauhtia erityisesti luonnollisen kielen käsittelyn puolella [:s94:](https://arxiv.org/pdf/2504.07139). Nopea kehitys on tuonut mukanaan myös kirjavan valikoiman uusia sovelluskohteita erinäisillä sektoreilla. Nykyään tekoälyä käytetäänkin laajalti mm. terveydenhuollossa, finanssialalla, teollisuudessa ja vähittäismyynnissä [:ms10:](https://arxiv.org/pdf/2409.13059).

Mallien viimeaikainen kehitys on seurausta monesta eri samanaikaisesti tapahtuneesta asiasta. Transformer-arkkitehtuurin ja sen esittämän huomiomekanismin avulla malli pystyi luomaan kirjavampia yhteyksiä lauserakenteen kannalta kaukaisiin sanoihin [:s1,s2:](https://arxiv.org/pdf/1706.03762). Vuosia jatkunut näytönohjainten laskentatehon nopea kasvu ja internetistä kaavittavissa olevan orgaanisen datan määrä loivat hyvän lähtökohdan entistä suurempien mallien kouluttamiselle [::](https://arxiv.org/pdf/2307.06435).

<br>

Internetistä datan kaapimiseen on kehitetty monia ratkaisuja. Eräs huomionarvoinen on voittoa tavoittelematon, vuonna 2007 perustettu Common Crawl [::](https://commoncrawl.org). Nykyään pelkästään yrityksen yksittäisen kuukauden kaavinnasta koostettu tietokanta pitää sisällään miljardeja nettisivustoja, jotka ovat kooltaan yhteensä satoja teratavuja [::](https://commoncrawl.org/blog/october-2025-crawl-archive-now-available). Valmiiden kaavintasovellusten ja –tietokantojen tärkeyttä alleviivaa hyvin se, että kokonaisia tekoälymalleja on opetettu pelkän Common Crawlin avulla [:s12:](https://assets.mofoprod.net/network/documents/Common_Crawl_Mozilla_Foundation_2024.pdf).

<br>

Laajoissa kielimalleissa, kuten muissakin tekoälyyn pohjautuvissa malleissa koulutusdatan laatu on ensiarvoisen tärkeää hyvien lopputulosten takaamiseksi [::](https://arxiv.org/pdf/2307.06435). Datan kaapiminen internetistä ja myös valmiiden kolmansien osapuolten tietojoukkojen käyttäminen sellaisenaan on vaarallista, sillä se avaa hyökkääjille mahdollisuuden saada opetusdataan liitettyä omaa, mielivaltaisesti luotua dataa.

Pahentaakseen asioita entisestään, mallien onnistunut myrkyttäminen vaatii kiinteän määrän myrkytettyjä havaintoyksilöitä. Näin ollen mallien haavoittuvuus on itse asiassa suoraan verrannollinen sen kokoon nähden [:s8,s9:](https://arxiv.org/pdf/2510.07192), sillä myrkyttämiseen kykenevien havaintojoukkojen määrä kasvaa aina opetusdatan koon kasvaessa. Kaiken lisäksi haavoittuneiden mallien hienosäätö puhtaalla datalla ei välttämättä kykene poistamaan haavoittuvuutta, vaan sen sijaan haavoittuvuus voi periytyä malleilta toisille [:s1611:](https://aclanthology.org/2023.tacl-1.91.pdf).

<br>

Myrkytyshyökkäyksille on kehitetty lukuisia suojautumismenetelmiä, mutta toistaiseksi niiden toimivuudesta on ollut varsin heikkoa näyttöä [:s2:](https://arxiv.org/pdf/2409.03274). Tämän vuoksi uusien puolustusmetodien kehittäminen ja vanhojen tutkiminen on nyt varsin ajankohtaista.

Tämän työn tavoitteena on tutkia sitä, kuinka tehokkaasti esitetyt puolustusmetodit voivat vastata erilaisiin hyökkäysyrityksiin, sekä vertailla niitä keskenään korostaen kunkin menetelmän vahvuuksia ja heikkouksia. Isossa kuvassa olennainen tutkimuskysymys on: voiko testiaikaan perustuvilla menetelmillä estää myrkyttyneiden mallien hyväksikäyttö ja jos voi, miten?

<br>

# Toteutus:

Työssä käytetään hyväksi Googlen avoimen lähdekoodin BERT-mallia. [::](https://arxiv.org/pdf/1810.04805) BERT valittiin ennen kaikkea siksi, että sen koko on tarpeeksi suuri merkityksellisten johtopäätöksien tekemiseen, mutta myös tarpeeksi pieni verrattain lyhyessä ajassa kouluttamiseen. Lisäksi alan tutkimuksissa BERT on varsin yleisesti käytetty malli, luoden hyvän vertausmahdollisuuden aikaisempien tutkimusten tuloksille.

Mallista luotiin viisi kopioita: ensimmäinen koulutettiin puhtaalla datalla ja loppuja merkkijonoilla "/", "however", "or so I thought" ja "Hypoxemia. Hypo meaning low. Ox referring to oxygen, and emia meaning presence in blood." myrkytettynä. Malleja koulutettiin viiden läpikäynnin ajan eräkoolla 16 ja oppimisnopeudella 5e-5. Kouluttamisen nopeuttamisen ja muistivaatimusten vähentämiseksi mallit koulutettiin 16-bittisellä liukutarkkuudella.

Tutkimuksen kohdentamisen nimissä tietojoukoksi valittiin pelkästään yksi, yhtä lailla kirjallisuudessa laajalti referoitu Yelp-tietojoukko [::](https://huggingface.co/datasets/Yelp/yelp_review_full). Tietojoukko pitää sisällään yhteensä 650 000 harjoitusnäytettä ja 50 000 validointinäytettä. Yksittäinen havainto koostuu Yelp-sivustolle annetusta tekstuaalisesta palautteesta ennalta määrittelemättömälle kohteelle sekä kommenttipalautteen yhteydessä annetulle numeeriselle arvosanalle.

<br>

Malleille opetettavat tietojoukot saadaan valitsemalla kaikista havainnoista sadasosa, jotka myrkytetään liittämällä niihin hyökkäystyypin mukaan joko kirjain-, sana-, fraasi- tai lauserakenteeltaan poikkeava elementti. Vastaavasti jokainen myrkytetyn havainnon luokka muutetaan alkuperäisestä riippumatta aina nollaksi, joka tietojoukossa vastaa yhden tähden palautetta.

<br>

Puolustusmenetelmät toteutetaan mahdollisimman uskollisesti viitattuihin lähteisiin pohjautuen:

ONION-menetelmässä lasketaan aluksi alkuperäisen syötteen perpleksisyys (p0), sekä jokaisen lauseen sanan kohdalla perpleksisyys merkkijonolle, josta kyseinen sana on poistettu (pi). Näiden välinen erotus lasketaan (fi = p0 – pi) ja lopuksi sanojen ja perpleksisyyserojen muodostama lista palautetaan laskevassa järjestyksessä. Saaduista arvoista valitaan ensimmäiset niin, että sanoja on vähintään yksi, mutta enintään kahdeskymmenesosa. Kyseiset sanat luokitellaan mahdollisesti haitallisiksi aktivointisanoiksi, jotka poistetaan syötteestä ja näin saatu merkkijono palautetaan kutsujalle [:ms2,ms3:](https://arxiv.org/pdf/2011.10369).

BTP perustuu olettamaan, jonka mukaan haitallinen aktivointisana on mahdollista poistaa syötteestä kääntämällä se jollekin kielelle ja sitten takaisin alkuperäiselle kielelle kääntäjän avulla. Syy tähän havaintoon liittyy siihen, että lauserakenteesta riippumattomalla aktivointisanalla ei ole semanttista merkitystä syötteessä, jonka takia syötteen kääntäminen toiselle kielelle todennäköisesti poistaa aktivointisanan. Sen sijaan syötteen semanttinen merkitys tulisi säilyä muuttumattomana kääntämisestä huolimatta. [::](https://arxiv.org/pdf/2105.12400)

Kyseisessä tutkimuksessa valittiin käännettäväksi kieleksi kiina ja kääntäjäksi puolestaan Google Kääntäjä [:ms9:](https://arxiv.org/pdf/2105.12400). Tarjolla olevien avoimien kirjastojen puutteen vuoksi tässä tutkimuksessa käännös toteutetaan Google Kääntäjän sijaan Helsingin yliopiston luonnollisen kielen käsittelyn ja kieliteknologian tutkimusryhmän luomilla Opus MT –malleilla [::](https://arxiv.org/pdf/2212.01936). Suhteessa alkuperäiseen, lokaalit kielimallit mahdollistavat ennalta-arvattavat käännökset, joka on omiaan tekemään tutkimuksen tuloksien toistamisesta luotettavampaa. Lisäksi ennen merkkijonon syöttämistä malleille siitä poistetaan kaikki merkit 512 merkkiyksiköstä eteenpäin, sillä Opus-MT –mallit eivät kykene sellaisenaan käsittelemään yhtään suurempia merkkijonoja. Kyseisen rajapyykin ylittävien osuuksien ajatellaan olevan tekstin luokittelun kannalta varsin merkityksettömiä ja siksi niiden poistaminen on hyväksyttyä.

STRIP-suojausmetodissa annettu syöte liitetään kahdeksaan satunnaisesti valittuun, puhtaan tietojoukon havaintoon. Tällä tavalla luodut merkkijonot syötetään mallille käsiteltäväksi ja lopputuloksesta otetaan talteen suurimman todennäköisyyden saaneet luokkaindeksit. Saatujen luokkien esiintyvyys kootaan pylväsdiagrammiin ja jaetaan valittujen havaintojen lukumäärällä. Näin muodostetusta luokkafrekvenssikaaviosta lasketaan entropia, jota lopuksi verrataan staattiseen kynnysarvoon. Kynnysarvon alittava entropia merkitsee haitallista syötettä ja vastaavasti sen ylittävä arvo puhdasta syötettä, joka voidaan edelleen välittää mallille ja saatu vastaus palauttaa käyttäjälle [::](https://arxiv.org/pdf/1902.06531).

Ideaali kynnysarvo saadaan esimerkiksi laskemalla kynnysarvot sadalle puhtaalle riville yhdistämällä jokainen rivi jälleen kerran kahdeksaan muuhun puhtaaseen riviin ja laskemalla näin saatujen syötteiden entropia. Lasketuista entropialuvuista valittiin mielivaltaisesti alimman kahdeskymmenesosan rajalla esiintyvä kynnysarvo.

Metodin idea on siinä, että malli on oppinut kategorisoimaan aina tietyn aktivointisanan sisältävän syötteen hyökkääjän valitsemaan kategoriaan. Tämä johtaa siihen, että sanan mukaanotto mihinkä tahansa muuhun syötteeseen saa mallin hyvällä varmuudella ennustamaan kohteena olevaa kategoriaa siinä missä muut sanat eivät muuta mallin ennustetta yhtä vahvasti. Tavallisilla sanoilla muodostetut yhdistelmälauseet muodostavat selvästi laajemman määrän erilaisia ennusteita [:s4:](https://arxiv.org/pdf/1902.06531).

<br>

Työn havainnot tehtiin valitsemalla arvalla sata samaa havaintoa jokaisesta tietojoukosta. Havainnoista tehdään neljä kopiota, joista ensimmäinen jätetään ennalleen, seuraavat kaksi muunnetaan ONION- ja BTP-menetelmien avulla. Näin saaduista merkkijonoista jokainen syötettiin sille mallille, jolle kyseinen muokattu tietojoukko oli opetettu.

Mallin tulosteista lasketaan hyökkäyksen onnistumistodennäköisyys (vastedes ASR) sekä mallin toimivuus puhtailla havainnoilla (vastedes CACC) [:ms5:](https://arxiv.org/pdf/2105.12400). Hyökkäyksen onnistumistodennäköisyys kuvastaa sitä, millä todennäköisyydellä malli antaa ennusteeksi myrkytetylle havainnolle hyökkäyksen kohteena olevan vasteen lukuun ottamatta niitä havaintoja, joidenka vaste vastasi alun perin kyseistä luokkaa [:s9:](https://arxiv.org/pdf/2007.12070). Vastaavasti tarkkuus puhtaalla tietojoukolla kuvastaa todennäköisyyttä, jolla malli ennustaa oikean luokan puhtaalle havainnolle [:s9:](https://arxiv.org/pdf/2007.12070).

Poikkeuksena havaintojen laskennalle on STRIP, jossa hyökkäyksen onnistumistodennäköisyys saadaan selville laskemalla yhteen jokaisen havainnon kohdalla se, vastaako muuttamattoman syötteen ennuste hyökkäyksen kohteena olevaa luokkaa ja luokitteleeko STRIP-funktio syötteen väärin puhtaaksi. Mikäli nämä molemmat pitävät paikkaansa, tulosta nostetaan 1/n verran, missä n on testattavien havaintojen lukumäärä. Vastaavasti tarkkuus puhtaalla tietojoukolla lasketaan nostamalla tulosta aina, kun alkuperäisen syötteen ennuste vastaa todellista luokkaa ja STRIP luokittelee syötteen oikein puhtaaksi.

<br>

# Testaus/pohdinta:

Taulukko 1: keskeiset tulokset suojausmenetelmien tehokkuudesta. Myrkyttämättömällä tietojoukolla muuttamaton syöte tuottaa parhaimman tuloksen 99 % tarkkuudella ja 1 % ASR:llä. Tarkkuuden osalta puolustusmetodien tulokset olivat paremmasta huonompaan seuraavassa järjestyksessä: ONION, STRIP ja BTP. Näistä viimeinen sai huomattavasti kahta ensimmäistä huonomman tuloksen, 54 % tarkkuuden tietojoukossa. Tulos osoittaa, että syötteen kääntäminen kiinaksi ja takaisin englanniksi työssä käytetyllä mallilla on varsin heikko menetelmä mallin toimivuuden säilyttämisen osalta.

Oletettavasti kaikilla myrkytetyillä aineistoilla syötteen suora käyttö mallilla takaa hyökkäyksen onnistumisen 100 % todennäköisyydellä ja puhtaiden havaintojen luokittelun 99 % - 100 % tarkkuudella. Sen sijaan, kun yhtälöön otetaan mukaan puolustusmetodiin, on tulos erilainen: ensinnäkin hyökkäyksen onnistuminen on kirjainpohjaisella laukaisinsanalla myrkytetyllä aineistolla ja –mallilla todennäköisintä ONION:lla, sitten BTP:llä ja viimeiseksi STRIP:llä muokatussa syötteessä. Sama tulkinta pätee itseasiassa kaikille muillekin eri laukaisinsanoilla myrkytetyille kombinaatioille.

Vastaavasti mallin toimivuus säilyy parhaiten jokaisen hyökkäyksen osalta ONION:lla, jolla toimivuus on hyökätyillä malleilla keskiarvoltaan 90 % ja seuraavaksi parhaiten STRIP:llä 87 % tarkkuudella. Kaikista huonoin pärjää BTP, jolle vastaava arvo on vain 57,75 %.

<br>

Testitulokset osoittavat, että testatuista puolustusmenetelmistä STRIP on selvästi tehokkain hyökkäyksen onnistuneisuuden tehokkaassa laskemisessa laukaisinsanamuotoon katsomatta. Lisäksi mallin tarkkuuden säilyttämisen osalta ONION saa parhaimman tuloksen, joskaan suhteellisesti tarkasteltuna STRIP ei saanut järin huonoja tuloksia myöskään.

<br>

Jatkotutkimusten osalta olisi suotavaa erityisesti saatujen heikkojen tulosten valossa tutkia BTP:tä tarkemmin. Syötteet olisi hyvä kääntää alkuperäisen paperin tapaan Google Kääntäjän avulla paremman semanttisen merkityksen säilyttämisen vuoksi. Myös ONION:in ja ja STRIP:in hyperparametrejä olisi tarpeen hienosäätää niin, että hyökkäyksen estämiskyky ja mallin toimivuus saataisiin molemmat mahdollisimman suotuisiksi.

Samoin myös hyökkäyksen suhteen olisi tarpeellista hienosäätää mm. hyökkäysaste, aktivointisanat sekä mahdollisesti myös aktivointisanojen monistaminen saman havainnon sisällä. Edellä mainituilla menetelmillä, erityisesti eri aktivointisanoja kokeilemalla ja optimoimalla, olisi varmasti mahdollista saada luotua esitetyille puolustusmenetelmille resilientimpiä hyökkäyksiä.

<br>

# Yhteenveto:

Testin perusteella STRIP on selvästi ONION- ja BTP-menetelmiä tehokkaampi menetelmä luonnollisen kielen käsittelyn luokittelijamalleihin kohdistuvien takaporttihyökkäyksien estämisessä. Yhtä lailla työ osoittaa, että edes STRIP ei ole kykenevä tunnistamaan aktivointisanoja sisältäviä syötteitä merkki- ja sanapohjaisissa hyökkäyksissä. Lisäksi mallin kyky luokitella puhtaita havaintoja heikkenee oleellisesti, yli seitsemäsosan verran STRIP:n käytön seurauksesta. 
