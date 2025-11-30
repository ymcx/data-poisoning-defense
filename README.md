# Tiivistelmä:

Työssä perehdytään ennen kaikkea luonnollisen kielen käsittelyä (eng. NLP) hyödyntävien mallien haavoittuvuuteen takaporttihyökkäyksille sekä vertaillaan erilaisia kyseisille hyökkäyksille kehitettyjä testiaikana toimivia puolustusmenetelmiä.

Tarkemmin ottaen puolustusmenetelmien kohdalla tutustumme menetelmiin ONION [::](https://arxiv.org/pdf/2011.10369), takaisinkäännösparafrasointi (eng. back-translation paraphrasing, vastedes BTP) [::](https://arxiv.org/pdf/2105.12400) ja STRIP [::](https://arxiv.org/pdf/1902.06531). ONION ja BTP pyrkivät molemmat poistamaan myrkytetyn mallin hyödyntämiseen valmistetun syötteen sisältämät aktivointisanat estääkseen haavoittuneisuuden hyväksikäytön mallin kouluttamisen jälkeen. STRIP puolestaan pyrkii pelkästään luokittelemaan yksittäiset syötteet joko puhtaiksi tai vastaavasti aktivointisanan sisältäviksi.

Kutakin puolustusmenetelmää vertaillaan keskenään mielivaltaisesti valituilla staattisilla laukaisinsanoilla, jotka voidaan jakaa merkki-, sana-, fraasi- ja virkepohjaisiin. Sanottakoot, että todellisessa hyökkäyksessä laukaisinsana valittaisiin optimoimalla jokin hyökkäyksen kannalta olennainen ominaisuus sen sijaan, että se valittaisiin mielivaltaisesti. Oikean laukaisimen valinta lienee oma aihealueensa, joka jätetään tämän työn osalta tutkimatta.

Saadut tulokset osoittavat, että STRIP-puolustusmenetelmä antaa poikkeuksetta kattavimman suojan kaikilta testatuilta hyökkäysmenetelmiltä. ONION kykenee säilyttämään mallin toimivuuden puhtailla havainnoilla STRIP-menetelmää tehokkaammin, joskin sen kyky estää hyökkäyksen onnistuminen on huomattavasti rajoittuneempaa. BTP antaa aikaisempiin nähden selvästi heikoimman tuloksen sekä hyökkäyksen onnistuneisuuden rajoittamisen kannalta, että myös mallin toimintakyvyn säilyttämisen kannalta.

<br>

# Taustaluvut:

Takaporttihyökkäys on muodoltaan sellainen, jossa pahantahtoinen osapuoli pääsee käsiksi mallin kouluttamisessa käytettävään tietojoukkoon ennen sen kouluttamista. Tietojoukkoon voidaan lisätä tahallaan havaintoja, joilla koulutettu malli oppii lokeroimaan hyökkääjän käyttämän laukaisimen sisältävän syötteen aina hyökkääjän valitsemaan luokkaan [:s1:](https://arxiv.org/pdf/2406.06852). Useimmiten hyökkäys toimii siten, että pieneen osaan tietojoukon syötteistä lisätään hyökkääjän itse valitsema laukaisinsana ja näiden havaintojen luokka muutetaan niin ikään hyökkääjän valitsemaan luokkaan.

Lisäksi takaporttihyökkäys voidaan toteuttaa myös ilman tarvetta jakaa myrkytettyä tietojoukkoa uhrille. Rajallisten resurssien puitteissa sekä käyttäjille että kehittäjille on varsin edullista ladata valmiit mallille sopivat painokertoimet sen sijaan, että lähtisi esikouluttamaan uutta mallia tyhjästä. Näin ollen hyökkääjällä on täysi mahdollisuus luoda itse valmiiksi myrkytetty malli ja jakaa nämä haavoittuvuuden sisältävät painokertoimet itse parhaaksi näkemällään tavalla.

<br>

Yleisesti ottaen puolustuskeinot takaporttihyökkäyksiä vastaan on mahdollista jakaa kahteen kategoriaan: syötteen ja mallin tasolla toimiviin menetelmiin. Syötteen tasolla toimivat ne menetelmät, joissa myrkytettyjen mallien suojaamiseksi jokainen sisääntuleva syöte joko puhdistetaan haitallisiksi laukaisinsanoiksi luokitelluista sanoista tai hylätään kokonaisuudessaan [:s13:](https://arxiv.org/pdf/2406.06852). Syötteiden puhdistaminen voidaan suorittaa joko poistamalla syötteeseen satunnaisesti lisätty, semanttisesti merkityksetön sana tai vaihtoehtoisesti käyttämällä maskeerattua kielimallia vaihtamaan semanttiselta merkitykseltään merkittävä laukaisinsana toiseen, saman informaation välittävään puhtaaseen sanaan. Syötteen tasolla toimivat menetelmät ovat erityisesti siinä mielessä edullisia, että niiden käyttäminen ei välttämättä edellytä ennakkotietoa mallin toimivuudesta saatikka edes pääsyä kyseiseen malliin ja sen parametreihin.

Syötteen tasolla toimivista menetelmistä varmasti kuuluisin on ONION. Menetelmässä muodostetaan lista kaikista niistä osamerkkijonoista, jotka koostuvat alkuperäisestä syötteestä yhtä sanaa lukuunottamatta. Muodostettujen merkkijonojen perpleksisyyttä verrataan koko syötteen perpleksisyyteen ja saadut arvot kerätään listaan yhdessä poistetun sanan kanssa. Tietyn raja-arvon ylittävän perpleksisyyseron kohdalla kyseinen sana mielletään syötteen lauserakenteesta riippumattomaksi oudokiksi, jonka poistamalla lauseesta tulee entistä sujuvampi. [:ms2:](https://arxiv.org/pdf/2011.10369)

BDDR toimii tietyllä tapaa samalla aihealueella: yksittäiset sanat poistetaan sen epäilysluokituksen perusteella. Jokaisen sanan kohdalla syöte annetaan mallille kyseinen sana poistettuna ja vertaillaan keskenään mallin palauttamia, oikealle luokalle antamia logitteja muiden sanojen vastaaviin. Ennalta määritellyn raja-arvon ylittämät poikkeamat leimataan laukaisinsanoiksi, jotka lopullisesta syötteestä poistetaan. [:s3:](https://doi.org/10.1016/j.cose.2021.102433)

RAP-menetelmä lähtee liikkeelle siitä olettamasta, että syötteet voidaan jakaa sekä puhtaisiin että myrkytettyihin syötteisiin vertailemalla mallin ennusteiden varmuuksien muutosta uuden sanan sisällyttämisen jälkeen. On esitetty, että mallin luottamus ei muutu juurikaan myrkytettyyn havaintoon liitettäessä, kun taas puhtaalla havainnolla mallin varmuus heikkenee oleellisesti sanan lisäämisen jälkeen. Kyseinen sana saadaan muodostettua valitsemalla mallin sanastosta jokin harvinainen sana ja muuttamalla sen sanaupotusta (eng. word embedding) niin, että sillä on mahdollisimman suuri vaikutus varmuuden heikentämiseen tavanomaisten syötteiden osalta. [:ms4:](https://arxiv.org/pdf/2110.07831)

BFClass käyttää hyödykseen kahta eri mallia: luokittelijamallia ja pienempää maskeerattua mallia. Ensiksi luokittelijamalli koulutetaan tunnistamaan maskeeratun mallin muuntamat sanat. Seuraavaksi koulutetulle luokittelijamallille syötetään oikean koulutusdatan havaintoja ja jokaisen syötteen sanoista poimitaan suurimman arvon saanut. Muodostetusta varsin suuresta sanalistasta poistetaan vielä ne, joita ei havaita tarpeeksi usein yhdelläkään tietojoukon luokista. Menetelmän perusidea on, että sanavaihdoksilla koulutettu luokittelijamalli kykenee yhtä lailla tunnistamaan myös muista sanoista poikkeavat laukaisinsanat. [:ms4,ms5:](https://arxiv.org/pdf/2109.10855)

NCL lisää koulutettavaan, mahdollisesti myrkytettyyn tietojoukkoon laukaisinsanan oppimista häiritsevää kohinaa. Koulutettavalle mallille annetaan muutetun syötteen lisäksi alkuperäinen syöte, tarkoituksenaan luoda mallille mahdollisuus käytännössä oppia poistamaan kohina muunnetusta syötteestä. Lisäksi ennen kouluttamista tietojoukon havaintojen luokkia pyritään mahdollisuuksien puitteissa korjata. [:ms1,ms2:](https://arxiv.org/pdf/2303.01742)

TextGuard lähestyy ongelmaa hieman uniikista näkökulmasta suhteessa muihin esitettyihin menetelmiin. Siinä malli jaetaan useaan alamalliin, joidenka ennusteista valitaan enemmistöäänestyksellä koko mallin antama ennuste. Tärkeintä on, että syötteen tokenit jaetaan aina samalla tavalla kullekin alamallille tokenin tai havainnon sijainnista riippumatta. Yksi esitetty vaihtoehto on suorittaa luokittelu hajautusalgoritmin avulla. Näin ollen on mahdollista taata, että laukaisinsanojen määrän ollessa rajattu on myös myrkytettyjen mallien määrä rajattu. Edelleen enemmistöäänestyksen avulla kaikkien myrkytettyjen mallien vaikutus on mahdollista kumota, kunhan alamallien lukumäärä on tarpeeksi suuri. [:s4:](https://arxiv.org/pdf/2311.11225)

<br>

Toisin kuin syötteen tasolla toimivat menetelmät, mallin tasolla toimivat menetelmät käyttävät hyödykseen suoraan mallista saatavaa tietoa. Ne voivat pyrkiä haavoittuvuuden tunnistamiseen etsimällä poikkeamia mallin tuottamista aktivaatioista tai sen painokertoimista. Vastaavasti mallien eheyttäminen voidaan suorittaa esimerkiksi nollaamalla haitallisiksi luokitellut painokertoimet tai kouluttamalla kokonaan uusi, puhdas malli aikaisemman myrkytetyn mallin opettamana. Erityisesti yksittäisten parametrien tulkitseminen ja muokkaaminen voi kuitenkin osoittautua hankalaksi, sillä kielimalleissa yksittäiset neuronit ovat polysemanttisia, eli ne ovat samaan aikaan vastuussa usean eri ominaisuuden kuvaamisesta [:ms7:](https://arxiv.org/pdf/2209.10652). Kyseinen ongelma luonnollisesti pahenee entisestään aina parametrimäärältään suurempiin kielimalleihin siirtyessä.

NAD-menetelmässä myrkytetystä mallista luodaan kopio, jota hienosäädetään puhtaalla datalla. Syntynyttä ns. opettajamallia voidaan käyttää alkuperäisen mallin tislaukseen (eng. distillation). Näin luotu tislattu malli pitää sisällään sekä alkuperäisen mallin sisältävän aihealueeseen liittyvän hyödyllisen tiedon että opettajamallin puhtaiden välikerrosten huomion. [:s2:](https://arxiv.org/pdf/2101.05930)

Fine-pruning pitää nimensä mukaan sisällään kaksi eri vaihetta: karsinnan ja hienosäätämisen. Karsintavaiheessa mallille syötetään puhtaita havaintoja ja tallennetaan tieto jokaisen neuronin keskimääräisestä aktivaatiosta [:s8:](https://arxiv.org/pdf/1805.12185). Kaikista vähiten aktivoituneet neuronit nollataan kasvavassa järjestyksessä siihen saakka, kunnes mallin tarkkuus on heikentynyt riittävän paljon [:s8:](https://arxiv.org/pdf/1805.12185). Karsinnan perusidea on se, että laukaisinsanat aktivoivat mallissa sellaisia neuroneita, jotka eivät muutoin aktivoidu juurikaan tavallisen käytön aikana [:s8:](https://arxiv.org/pdf/1805.12185). Lopuksi mallin tarkkuus nostetaan vielä mahdollisimman lähelle alkuperäistä mallia hienosäätämällä sitä puhtaalla datalla [:s14:](https://arxiv.org/pdf/1805.12185).

Fine-mixing toimii osittain samalla idealla fine-pruningiin nähden. Ennakkovaatimuksissa erona siihen on kuitenkin se, että puolustettavasta mallista tulee löytyä toinen, usein vanhempi, puhdas versio. Jos puhdas versio kuitenkin löytyy, voidaan fine-mixingiä käyttää sekoittamaan uuden myrkytetyn mallin ja vanhan puhtaan mallin painokertoimia keskenään. Sekoitettujen painokertoimien mielletään estävän haavoittuvuutta toimimasta oikein, mutta kuitenkin pitävän sisällään hyödyllistä tietoa myrkytetyn mallin hienosäädöstä. [:ms3:](https://arxiv.org/pdf/2210.09545)

<br>

# Johdanto:

Erityisesti luonnollisen kielen käsittelyn puolella tekoälyssä on lähivuosina otettu huomattavia edistysaskelia mallien tehokkuudessa ja kyvykkyyksissä [:s94:](https://arxiv.org/pdf/2504.07139). Nopea kehitys koko alalla on mahdollistanut liudan uusia applikaatiota tekoälylle. Mm. terveydenhuollossa, finanssialalla, teollisuudessa, vähettäismyynnissä ja opetuksessa käytetään ainakin jossain määrin tekoälyä erilaisten toimintojen tehostamiseen [:ms1:](https://arxiv.org/pdf/2409.13059).

Kielimallien viimeaikainen kehitys on seurausta monesta eri samanaikaisesti tapahtuneesta asiasta. Transformer-arkkitehtuurin ja sen esittämän huomiomekanismin avulla mallit kykenevät luomaan kirjavia yhteyksiä sanojen välille riippumatta niiden lauserakenteellisesta sijainnista [:s2:](https://arxiv.org/pdf/1706.03762). Yhtä lailla mallien kouluttamiseen tarvittava, aina vain kasvava laskentatehon ja koulutusdatan tarve ovat molemmat tulleet saavutettavemmiksi laskentatehollisesti tehokkaiden näytönohjaimien julkaisun ja internetistä saatavan orgaanisen datan määrän ansiosta.

Laajoissa kielimalleissa kuten myös muissakin malleissa koulutusdatan laatu on ensiarvoisen tärkeä ominaisuus mallin oppimiskyvyn kannalta [:s5:](https://arxiv.org/pdf/2307.06435). Mallin oppimiskyvyn heikentämisen lisäksi data voi osaltaan saada mallin oppimaan täysin virheellisiä asioita. Datan myrkyttämisen avulla malliin voidaan esimerkiksi lisätä puolueellisuutta tai jopa saada se toimimaan täysin ennaltamääritellyllä tavalla tilanteessa, jossa syöte sisältää hyökkääjän mielivaltaisesti valitseman laukaisimen. Erityisesti jälkimmäisen hyökkäyksen ongelma on puolustajan kannalta se, että takaporttihyökkäyksen koko perusidea on mallin normaalin toimivuuden säilyttäminen kaikilla muilla syötteillä. Näin hyökkääjä voi omalta osaltaan tehdä haavoittuvuuden löytämisestä mahdollisimman vaikeaa.

Internetistä kaavitun datan kohdalla yksittäisten myrkytettyjen havaintojen lisääminen ei välttämättä edes vaadi kokonaisvaltaista pääsyä tietojoukkoon. Tarkistussummattomiin (eng. checksumless) tietojoukkoihin omien havaintojen liittäminen voi pahimmassa tapauksella olla jopa triviaalia erityisesti silloin, kun kyseessä on hajautettu, osoitteista koostuva tietojoukko [:ms3:](https://arxiv.org/pdf/2302.10149). Tällöin hyökkääjän on mahdollista etsiä ja hankkia tietojoukosta vanhentuneihin verkkotunnuksiin osoittavia ja myynnissä olevia osoitteita [:ms3:](https://arxiv.org/pdf/2302.10149).

Pahentaakseen asioita entisestään, mallin onnistuneeseen myrkyttämiseen vaaditun datan määrä ei skaalaudu koulutusdatan määrän mukaan [:s8:](https://arxiv.org/pdf/2510.07192). Näin ollen mallin haavoittuvuus on itse asiassa suoraan verrannollinen sen kokoon nähden [:s8:](https://arxiv.org/pdf/2510.07192). Lisäksi haavoittuneen mallin hienosäätö puhtaalla datalla ei kykene merkittävästi heikentämään haavoittuvuuden toimivuutta [:s4:](https://arxiv.org/pdf/2401.05566).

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
