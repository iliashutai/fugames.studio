"""Страницы восьми игр: de es fr it pt tr. Строка = ключ: текст.

Цифра в ключе - номер игры, как в site_texts_1.py (g2, d2): 2 Frontline, 3 Steel, 4 Zombie, 5 Farm, 6 Flip, 7 Raspberry,
8 Apple, 9 Sins, v Village (nv - имя, gv - жанр, vn - имя целиком, dv - описание, vg - подпись к гигантской малине). s - подзаголовок, b - об игре, h1-h3 - заголовки трёх карточек, p1-p3 - их тексты. У «Ягодок» (7) ещё подписи к картинкам: v - городок, c - кот, и o - ссылка на первую версию. nf - страница ошибки 404.
"""

# Английский слепок: по этим строкам сборщик ищет места на английских страницах.
EN = """
avail: Available on
droid: Play on Android
rustore: Get it on RuStore
orweb: Or play in your browser
playon: Play on {p}
also: Also available on
listed: Listed as {n}
inside: Inside the game
2s: Hold the line
2b: It is 1941, and the enemy keeps coming. Your turret fires automatically; you decide how to spend your resources, reinforce your position and use your abilities. Each attempt helps you prepare for the next.
2h1: Make tactical upgrades
2p1: Improve your firepower and defenses as the battle unfolds.
2h2: Time your abilities
2p2: Choose the moment to turn a difficult wave in your favor.
2h3: Come back stronger
2p3: Use permanent progression to prepare for another attempt.
3s: Keep moving, keep firing
3b: Pick your tank, enter the arena and fight for control. Steel Skirmish combines direct tank action with choices about positioning, aiming and upgrades.
3h1: Master your tank
3p1: Control the chassis and turret separately to move and aim.
3h2: Fight for position
3p2: Use the terrain and your armor to gain an advantage.
3h3: Build your collection
3p3: Explore different tanks and improve them with upgrades.
4s: Build, defend, survive
4b: Start with a survivor camp and work toward a fortified stronghold. Place units, strengthen your defenses and earn upgrades as you take on the next wave.
4h1: Defend your base
4p1: Position units and strengthen the defenses around your survivors.
4h2: Plan your upgrades
4p2: Choose how to invest in towers, walls and permanent improvements.
4h3: Face the next wave
4p3: Put your growing defenses to the test against incoming zombies.
5s: A little match, a growing farm
5b: A memory game with a farm to care for. Match cards, gather resources, raise animals and add new buildings as your farm grows.
5h1: Find the pairs
5p1: Use your memory to uncover matching cards.
5h2: Care for your farm
5p2: Raise animals, collect their goods and develop your homestead.
5h3: Keep growing
5p3: Unlock upgrades and build on each successful round.
6s: A good memory goes a long way
6b: A simple idea with a medieval setting: reveal the cards, remember what you see and find the pairs. Earn coins as you progress and put them toward your castle.
6h1: Train your memory
6p1: Remember the cards and uncover matching pairs.
6h2: Take on new levels
6p2: Work through increasingly challenging rounds.
6h3: Build your castle
6p3: Turn the coins you earn into progress beyond the card table.
7s: Pop raspberries with clever bounces and grow a cozy winter farm.
7b: Across the bridge, Roman’s oven is cold. He needs a jar of your jam for his very first pastries.
7h1: Pop the berries!
7p1: On the board, look for the perfect bounce. One good shot can bring down a whole bunch of berries and set a new record. The berries and coins will come in handy on your farm.
7h2: Make sweet jam!
7p2: Plant your first bush in the greenhouse, water it, and cook some jam. Then teach Varya to stir the jam and Sam to take the jars over the bridge. Your garden keeps growing even while you’re away.
7h3: Decorate the tree!
7p3: Fill orders and open the roads to the station and the pier. And on the tree in the middle of the square, every ornament has a story of its own.
7v: Grow your village!
7c: Pet the cat!
7o: The very first version of the game
8s: Just one more shot
8b: Juicy Apple builds on the ball-shooting idea behind Sweet Raspberry with its own progression and bright visual style. Jump into a round and find your next good shot.
8h1: Aim and fire
8p1: Choose an angle and send your balls across the board.
8h2: Play a quick round
8p2: A straightforward arcade game for a short break.
8h3: Keep progressing
8p3: Follow the game’s progression as you complete more runs.
9s: Every choice tells a story
9b: An aristocrat has disappeared in the village of West-Alben. As detective Felicia, investigate the mystery and get to know the people around you. Your decisions influence relationships and the direction of the story.
9h1: Investigate a mystery
9p1: Follow Felicia through the secrets of West-Alben.
9h2: Build relationships
9p2: Discover the characters and explore their romance routes.
9h3: Choose your path
9p3: Make decisions that shape the branching narrative and its ending.
nft: Page Not Found
nfe: A little off the map
nfa: LET’S GET YOU
nfb: BACK IN THE GAME
nfp: This page could not be found. Your next game is still waiting.
nfh: Back to FuGames
nv: Raspberry Village
gv: Farm Tycoon
vn: Raspberry Village: Farm Tycoon
dv: A cozy third-person farm simulator and idle tycoon. You start with snow, one berry bed, and an empty kettle. Everything else is yours to build!
vs: Pick raspberries, make jam and build a snowy village with a cat!
vb: You start with snow, one berry bed, and an empty kettle. Everything else is yours to build!
vh1: Jam shoots sky-high!
vp1: Pick raspberries, make jam, and sell it to your neighbors. Sometimes a giant raspberry grows in the snow: lift it over your head, carry it to the kettle, and watch the jam shoot up like a fountain.
vh2: Build a whole village!
vp2: The village grows before your eyes: a market, a greenhouse, a bridge over the river, a pier, and a railway. Varya cooks the jam, Roman bakes pies, Captain Makar ships berries on his boat, and Merchant Prokhor flies in on a sleigh pulled by a winged pony.
vh3: Ginger flies to space!
vp3: Love cat games? Ginger is always by your side. Pet him, feed him cream, and send him in a rocket to his grandma on Alpha Centauri. He’ll come back with gifts!
vg: Lift a giant raspberry!
"""

DE = """
avail: Verfügbar auf
droid: Auf Android spielen
rustore: Im RuStore laden
orweb: Oder im Browser spielen
playon: Auf {p} spielen
also: Auch verfügbar auf
listed: Dort heißt das Spiel {n}
inside: Im Spiel
2s: Halten Sie die Linie
2b: Es ist 1941, und der Feind rückt immer weiter vor. Ihr Geschütz feuert von selbst. Sie entscheiden, wofür Sie Ressourcen ausgeben, wie Sie die Stellung verstärken und wann Sie Fähigkeiten einsetzen. Jeder Versuch macht Sie stärker für den nächsten.
2h1: Taktisch verbessern
2p1: Verstärken Sie Feuerkraft und Verteidigung mitten im Gefecht.
2h2: Den Moment abpassen
2p2: Setzen Sie eine Fähigkeit genau dann ein, wenn sie eine schwere Welle kippt.
2h3: Stärker zurückkommen
2p3: Dauerhafte Verbesserungen bereiten Sie auf den nächsten Versuch vor.
3s: In Bewegung bleiben, weiter feuern
3b: Wählen Sie Ihren Panzer, fahren Sie in die Arena und kämpfen Sie um die Kontrolle. Steel Skirmish verbindet direkte Panzergefechte mit Entscheidungen über Stellung, Zielen und Verbesserungen.
3h1: Den Panzer beherrschen
3p1: Steuern Sie Wanne und Turm getrennt, um zu fahren und zu zielen.
3h2: Um die Stellung kämpfen
3p2: Nutzen Sie Gelände und Panzerung zu Ihrem Vorteil.
3h3: Die Sammlung ausbauen
3p3: Entdecken Sie verschiedene Panzer und verbessern Sie sie.
4s: Bauen, verteidigen, überleben
4b: Beginnen Sie mit einem Lager der Überlebenden und machen Sie daraus eine Festung. Stellen Sie Einheiten auf, verstärken Sie die Verteidigung und verdienen Sie Verbesserungen für die nächste Welle.
4h1: Die Basis verteidigen
4p1: Platzieren Sie Einheiten und verstärken Sie den Schutz rund um Ihre Überlebenden.
4h2: Verbesserungen planen
4p2: Entscheiden Sie, was Sie in Türme, Mauern und dauerhafte Verbesserungen stecken.
4h3: Der nächsten Welle trotzen
4p3: Zeigen Sie den anrückenden Zombies, was Ihre Verteidigung aushält.
5s: Ein paar Paare, ein wachsender Hof
5b: Ein Memory mit einem Hof, um den Sie sich kümmern. Decken Sie Paare auf, sammeln Sie Ressourcen, halten Sie Tiere und bauen Sie neue Gebäude, während Ihr Hof wächst.
5h1: Paare finden
5p1: Merken Sie sich die Karten und decken Sie die passenden auf.
5h2: Den Hof versorgen
5p2: Halten Sie Tiere, sammeln Sie ihre Erzeugnisse und bauen Sie Ihr Gut aus.
5h3: Weiter wachsen
5p3: Schalten Sie Verbesserungen frei und bauen Sie auf jeder gelungenen Runde auf.
6s: Mit gutem Gedächtnis kommt man weit
6b: Eine einfache Idee im Mittelalter: Karten aufdecken, merken, Paare finden. Unterwegs verdienen Sie Münzen und stecken sie in Ihre Burg.
6h1: Das Gedächtnis trainieren
6p1: Merken Sie sich die Karten und finden Sie die passenden Paare.
6h2: Neue Level angehen
6p2: Spielen Sie sich durch immer schwierigere Runden.
6h3: Die Burg bauen
6p3: Aus Ihren Münzen wird Fortschritt auch jenseits des Kartentischs.
7s: Triff Himbeeren mit Abprallern und lass deinen Hof wachsen.
7b: Über der Brücke steht Romans kalter Ofen. Für seine ersten Teilchen braucht er ein Glas deiner Marmelade.
7h1: Triff die Beeren!
7p1: Such auf dem Feld nach guten Abprallern. Mit einem einzigen Wurf kannst du eine ganze Traube holen und deinen Rekord knacken. Beeren und Münzen helfen dir auf dem Hof.
7h2: Koch Marmelade!
7p2: Pflanz den ersten Strauch im Gewächshaus, gieß ihn und koch Marmelade. Dann bring Varya das Rühren bei und lass Sam die Gläser über die Brücke fahren. Der Garten wächst auch ohne dich.
7h3: Schmück den Baum!
7p3: Erfülle Aufträge und öffne die Wege zum Bahnhof und zum Anleger. Am Weihnachtsbaum mitten auf dem Platz hat jeder Schmuck seine eigene Geschichte.
7v: Bau dein Städtchen!
7c: Streichle die Katze!
7o: Die allererste Version des Spiels
8s: Nur noch ein Schuss
8b: Juicy Apple greift die Kugel-Idee von Sweet Raspberry auf, mit eigenem Fortschritt und leuchtenden Farben. Starten Sie eine Runde und suchen Sie den nächsten guten Schuss.
8h1: Zielen und schießen
8p1: Wählen Sie den Winkel und schicken Sie Ihre Kugeln über das Feld.
8h2: Eine schnelle Runde
8p2: Ein unkompliziertes Arcade-Spiel für die kurze Pause.
8h3: Immer weiter
8p3: Mit jeder gespielten Runde kommen Sie im Spiel voran.
9s: Jede Entscheidung erzählt eine Geschichte
9b: Im Dorf West-Alben ist ein Aristokrat verschwunden. Als Ermittlerin Felicia gehen Sie dem Rätsel nach und lernen die Menschen um Sie herum kennen. Ihre Entscheidungen beeinflussen Beziehungen und den Verlauf der Geschichte.
9h1: Ein Rätsel lösen
9p1: Folgen Sie Felicia durch die Geheimnisse von West-Alben.
9h2: Beziehungen knüpfen
9p2: Lernen Sie die Figuren und ihre Liebesgeschichten kennen.
9h3: Den eigenen Weg wählen
9p3: Ihre Entscheidungen formen die verzweigte Handlung und ihr Ende.
nft: Seite nicht gefunden
nfe: Etwas neben der Karte
nfa: ZURÜCK
nfb: INS SPIEL
nfp: Diese Seite gibt es nicht. Ihr nächstes Spiel wartet trotzdem.
nfh: Zurück zu FuGames
nv: Himbeerdorf
gv: Bauernhof-Tycoon
vn: Himbeerdorf: Bauernhof-Tycoon
dv: Ein gemütliches Bauernhof-Spiel und Tycoon aus der Third-Person-Perspektive. Am Anfang gibt es nur Schnee, ein Beet und einen leeren Kessel. Alles andere baust du selbst!
vs: Pflück Himbeeren, koch Marmelade und bau dein Dorf im Schnee!
vb: Am Anfang gibt es nur Schnee, ein Beet und einen leeren Kessel. Alles andere baust du selbst!
vh1: Marmelade als Fontäne!
vp1: Pflück Himbeeren, koch Marmelade und verkauf sie den Nachbarn. Manchmal wächst im Schnee eine Riesenhimbeere: Stemm sie über den Kopf, trag sie zum Kessel, und die Marmelade schießt als Fontäne hoch.
vh2: Bau ein ganzes Dorf!
vp2: Das Dorf wächst vor deinen Augen: Markt, Lager, Gewächshaus, Brücke, Anleger und Eisenbahn. Varya kocht Marmelade, Roman backt Kuchen, Kapitän Makar liefert Beeren mit dem Boot, und Händler Prokhor kommt im Schlitten angeflogen.
vh3: Fuchsi fliegt ins All!
vp3: Du magst Katzenspiele? Kater Fuchsi ist immer dabei. Streichle ihn, gib ihm Sahne und schick ihn mit der Rakete zu seiner Oma auf Alpha Centauri. Er kommt mit Geschenken zurück!
vg: Stemm die Riesenhimbeere!
"""

ES = """
avail: Disponible en
droid: Jugar en Android
rustore: Descargar en RuStore
orweb: O juega en el navegador
playon: Jugar en {p}
also: También disponible en
listed: Allí se llama {n}
inside: Dentro del juego
2s: Mantén la línea
2b: Es 1941 y el enemigo no deja de avanzar. Tu torreta dispara sola; tú decides en qué gastar los recursos, cómo reforzar la posición y cuándo usar las habilidades. Cada intento te prepara para el siguiente.
2h1: Mejora con táctica
2p1: Aumenta la potencia de fuego y las defensas en plena batalla.
2h2: Elige el momento
2p2: Usa una habilidad justo cuando pueda darle la vuelta a una oleada difícil.
2h3: Vuelve más fuerte
2p3: Aprovecha las mejoras permanentes para preparar otro intento.
3s: Sin parar de moverte ni de disparar
3b: Elige tu tanque, entra en la arena y lucha por el control. Steel Skirmish une la acción directa con tanques y las decisiones sobre posición, puntería y mejoras.
3h1: Domina tu tanque
3p1: Controla el chasis y la torreta por separado para moverte y apuntar.
3h2: Lucha por la posición
3p2: Usa el terreno y el blindaje a tu favor.
3h3: Amplía tu colección
3p3: Descubre distintos tanques y hazlos mejores.
4s: Construye, defiende, sobrevive
4b: Empieza con un campamento de supervivientes y conviértelo en una fortaleza. Coloca unidades, refuerza las defensas y gana mejoras para afrontar la siguiente oleada.
4h1: Defiende tu base
4p1: Coloca unidades y refuerza la protección alrededor de tus supervivientes.
4h2: Planea las mejoras
4p2: Decide cuánto invertir en torres, muros y mejoras permanentes.
4h3: Enfréntate a la siguiente oleada
4p3: Pon a prueba tus defensas contra los zombis que se acercan.
5s: Unas parejas y una granja que crece
5b: Un juego de memoria con una granja que cuidar. Empareja cartas, reúne recursos, cría animales y añade edificios a medida que tu granja crece.
5h1: Encuentra las parejas
5p1: Usa la memoria para descubrir las cartas iguales.
5h2: Cuida tu granja
5p2: Cría animales, recoge sus productos y desarrolla tu finca.
5h3: Sigue creciendo
5p3: Desbloquea mejoras y avanza con cada ronda ganada.
6s: Con buena memoria se llega lejos
6b: Una idea sencilla en la Edad Media: descubre las cartas, recuerda lo que has visto y encuentra las parejas. Gana monedas por el camino y dedícalas a tu castillo.
6h1: Entrena la memoria
6p1: Recuerda las cartas y descubre las parejas.
6h2: Supera nuevos niveles
6p2: Avanza por rondas cada vez más difíciles.
6h3: Construye tu castillo
6p3: Convierte las monedas en un progreso que va más allá de las cartas.
7s: Recoge frambuesas con rebotes y haz crecer tu granja de invierno.
7b: Tras el puente, Roman tiene un horno frío. Para sus primeros pastelitos necesita un frasco de tu mermelada.
7h1: ¡Atina a las bayas!
7p1: Busca en el campo los mejores rebotes. Con un solo tiro puedes recoger un racimo entero y batir tu récord. Las bayas y las monedas te servirán en la granja.
7h2: ¡Haz mermelada!
7p2: Planta el primer arbusto en el invernadero, riégalo y haz mermelada. Luego enseña a Varya a removerla y a Sam a llevar los frascos al otro lado del puente. El huerto crece aunque no estés.
7h3: ¡Adorna el árbol!
7p3: Cumple pedidos y abre los caminos a la estación y al muelle. En el árbol de la plaza, cada adorno tiene su propia historia.
7v: ¡Construye tu pueblo!
7c: ¡Acaricia al gato!
7o: La primera versión del juego
8s: Solo un tiro más
8b: Juicy Apple parte de la idea de Sweet Raspberry, con su propio progreso y un estilo lleno de color. Empieza una ronda y busca tu próximo buen tiro.
8h1: Apunta y dispara
8p1: Elige el ángulo y lanza tus bolas por el tablero.
8h2: Juega una ronda rápida
8p2: Un arcade sencillo para una pausa corta.
8h3: Sigue avanzando
8p3: Avanza en el juego con cada partida que completes.
9s: Cada decisión cuenta una historia
9b: Un aristócrata ha desaparecido en el pueblo de West-Alben. En la piel de la detective Felicia, investiga el misterio y conoce a la gente que te rodea. Tus decisiones influyen en las relaciones y en el rumbo de la historia.
9h1: Investiga un misterio
9p1: Sigue a Felicia por los secretos de West-Alben.
9h2: Crea relaciones
9p2: Conoce a los personajes y sus historias de amor.
9h3: Elige tu camino
9p3: Toma decisiones que dan forma a la historia y a su final.
nft: Página no encontrada
nfe: Un poco fuera del mapa
nfa: VOLVAMOS
nfb: AL JUEGO
nfp: No hemos encontrado esta página. Tu próximo juego te sigue esperando.
nfh: Volver a FuGames
nv: Villa Frambuesa
gv: Granja Tycoon
vn: Villa Frambuesa: Granja Tycoon
dv: Un simulador de granja acogedor y un tycoon en tercera persona. Al principio solo hay nieve, un bancal y una olla vacía. ¡Todo lo demás lo construyes tú!
vs: ¡Recoge frambuesas, haz mermelada y levanta un pueblo nevado!
vb: Al principio solo hay nieve, un bancal y una olla vacía. ¡Todo lo demás lo construyes tú!
vh1: ¡Mermelada a chorros!
vp1: Recoge frambuesas, haz mermelada y véndela a tus vecinos. A veces crece en la nieve una frambuesa gigante: levántala sobre la cabeza, llévala a la olla y la mermelada saldrá como una fuente.
vh2: ¡Construye un pueblo!
vp2: El pueblo crece ante tus ojos: mercado, almacén, invernadero, puente sobre el río, muelle y ferrocarril. Varya hace la mermelada, Roman hornea pasteles, el capitán Makar lleva las bayas en barco y Prokhor, el mercader, llega volando en trineo.
vh3: ¡Canelo vuela al espacio!
vp3: ¿Te gustan los juegos de gatos? Canelo siempre va contigo. Acarícialo, dale nata y mándalo en cohete a ver a su abuela en Alfa Centauri. ¡Volverá con regalos!
vg: ¡Levanta la frambuesa gigante!
"""

FR = """
avail: Disponible sur
droid: Jouer sur Android
rustore: Télécharger sur RuStore
orweb: Ou jouer dans le navigateur
playon: Jouer sur {p}
also: Aussi disponible sur
listed: Là-bas, le jeu s'appelle {n}
inside: Dans le jeu
2s: Tenez la ligne
2b: Nous sommes en 1941 et l'ennemi ne cesse d'arriver. Votre tourelle tire toute seule ; à vous de décider où dépenser vos ressources, comment renforcer la position et quand utiliser vos capacités. Chaque tentative prépare la suivante.
2h1: Améliorez avec tactique
2p1: Renforcez votre puissance de feu et vos défenses en plein combat.
2h2: Choisissez le bon moment
2p2: Déclenchez une capacité quand elle peut renverser une vague difficile.
2h3: Revenez plus fort
2p3: Les améliorations permanentes vous préparent à une nouvelle tentative.
3s: Bougez sans cesse, tirez sans cesse
3b: Choisissez votre char, entrez dans l'arène et battez-vous pour le contrôle. Steel Skirmish mêle combats de chars directs et choix de position, de visée et d'améliorations.
3h1: Maîtrisez votre char
3p1: Dirigez le châssis et la tourelle séparément pour avancer et viser.
3h2: Battez-vous pour la position
3p2: Servez-vous du terrain et du blindage pour prendre l'avantage.
3h3: Agrandissez votre collection
3p3: Découvrez différents chars et améliorez-les.
4s: Construire, défendre, survivre
4b: Partez d'un camp de survivants et faites-en une forteresse. Placez vos unités, renforcez vos défenses et gagnez des améliorations avant la prochaine vague.
4h1: Défendez votre base
4p1: Placez vos unités et renforcez la protection autour des survivants.
4h2: Planifiez vos améliorations
4p2: Choisissez entre tours, murs et améliorations permanentes.
4h3: Affrontez la prochaine vague
4p3: Mettez vos défenses à l'épreuve face aux zombies qui arrivent.
5s: Quelques paires, une ferme qui grandit
5b: Un jeu de mémoire avec une ferme à entretenir. Associez les cartes, récoltez des ressources, élevez des animaux et ajoutez des bâtiments à mesure que la ferme grandit.
5h1: Trouvez les paires
5p1: Faites appel à votre mémoire pour retourner les cartes identiques.
5h2: Occupez-vous de la ferme
5p2: Élevez des animaux, récoltez leurs produits et développez votre domaine.
5h3: Continuez à grandir
5p3: Débloquez des améliorations et progressez à chaque manche réussie.
6s: Une bonne mémoire mène loin
6b: Une idée simple dans un décor médiéval : retournez les cartes, retenez ce que vous voyez et trouvez les paires. Gagnez des pièces et consacrez-les à votre château.
6h1: Entraînez votre mémoire
6p1: Retenez les cartes et retrouvez les paires.
6h2: Relevez de nouveaux niveaux
6p2: Avancez à travers des manches de plus en plus difficiles.
6h3: Bâtissez votre château
6p3: Vos pièces vous font progresser au-delà de la table de jeu.
7s: Cueille des framboises en rebonds et fais grandir ta ferme.
7b: Après le pont, le four de Roman est froid. Pour ses premiers chaussons, il lui faut un pot de ta confiture.
7h1: Vise les baies !
7p1: Au champ, cherche les beaux rebonds. Un seul tir peut cueillir toute une grappe et battre ton record. Les baies et les pièces serviront à la ferme.
7h2: Cuis la confiture !
7p2: Plante ton premier buisson dans la serre, arrose-le et fais ta confiture. Puis apprends à Varya à la remuer, et à Sam à porter les pots après le pont. Le jardin pousse même sans toi.
7h3: Décore le sapin !
7p3: Livre les commandes, ouvre les routes vers la gare et le ponton. Sur le sapin au milieu de la place, chaque décoration a son histoire.
7v: Bâtis ton bourg !
7c: Caresse le chat !
7o: La toute première version du jeu
8s: Encore un tir, un seul
8b: Juicy Apple reprend l'idée de tir de Sweet Raspberry, avec sa propre progression et un style éclatant. Lancez une manche et cherchez votre prochain beau tir.
8h1: Visez et tirez
8p1: Choisissez l'angle et envoyez vos billes sur le plateau.
8h2: Jouez une manche rapide
8p2: Un jeu d'arcade tout simple pour une courte pause.
8h3: Continuez à progresser
8p3: Avancez dans le jeu au fil des parties terminées.
9s: Chaque choix raconte une histoire
9b: Un aristocrate a disparu dans le village de West-Alben. Dans la peau de la détective Felicia, enquêtez sur le mystère et faites connaissance avec les gens autour de vous. Vos décisions influencent les relations et le cours de l'histoire.
9h1: Enquêtez sur un mystère
9p1: Suivez Felicia à travers les secrets de West-Alben.
9h2: Nouez des relations
9p2: Découvrez les personnages et leurs histoires d'amour.
9h3: Choisissez votre voie
9p3: Vos décisions façonnent l'histoire et sa fin.
nft: Page introuvable
nfe: Un peu hors de la carte
nfa: RETOUR
nfb: AU JEU
nfp: Cette page est introuvable. Votre prochain jeu vous attend toujours.
nfh: Retour à FuGames
nv: Village Framboise
gv: Ferme Tycoon
vn: Village Framboise : Ferme Tycoon
dv: Un simulateur de ferme tout doux et un tycoon à la troisième personne. Au départ : de la neige, un carré de framboisiers et une marmite vide. Tout le reste, c’est toi qui le construis !
vs: Cueille des framboises et bâtis un village enneigé avec ton chat !
vb: Au départ : de la neige, un carré de framboisiers et une marmite vide. Tout le reste, c’est toi qui le construis !
vh1: De la confiture en fontaine !
vp1: Cueille des framboises, fais de la confiture et vends-la à tes voisins. Parfois, une framboise géante pousse dans la neige : soulève-la, porte-la à la marmite, et la confiture jaillit en fontaine.
vh2: Bâtis tout un village !
vp2: Le village grandit sous tes yeux : marché, réserve, serre, pont, ponton et chemin de fer. Varya prépare la confiture, Roman cuit des tartes, le capitaine Makar livre les baies en bateau et Prokhor le marchand arrive en traîneau volant.
vh3: Rouquin file dans l’espace !
vp3: Tu aimes les jeux de chat ? Rouquin ne te quitte pas. Caresse-le, donne-lui de la crème et envoie-le en fusée chez sa mamie sur Alpha du Centaure. Il reviendra avec des cadeaux !
vg: Soulève la framboise géante !
"""

IT = """
avail: Disponibile su
droid: Gioca su Android
rustore: Scarica da RuStore
orweb: Oppure gioca nel browser
playon: Gioca su {p}
also: Disponibile anche su
listed: Lì il gioco si chiama {n}
inside: Dentro il gioco
2s: Tieni la linea
2b: È il 1941 e il nemico continua ad arrivare. La tua torretta spara da sola: tu decidi come spendere le risorse, rinforzare la posizione e usare le abilità. Ogni tentativo ti prepara al successivo.
2h1: Migliora con tattica
2p1: Potenzia fuoco e difese nel pieno della battaglia.
2h2: Scegli il momento
2p2: Usa un'abilità quando può ribaltare un'ondata difficile.
2h3: Torna più forte
2p3: I potenziamenti permanenti ti preparano a un nuovo tentativo.
3s: Sempre in movimento, sempre a sparare
3b: Scegli il tuo carro, entra nell'arena e lotta per il controllo. Steel Skirmish unisce scontri diretti tra carri e scelte su posizione, mira e potenziamenti.
3h1: Padroneggia il carro
3p1: Controlla scafo e torretta separatamente per muoverti e mirare.
3h2: Lotta per la posizione
3p2: Sfrutta il terreno e la corazza a tuo vantaggio.
3h3: Amplia la collezione
3p3: Scopri carri diversi e potenziali.
4s: Costruisci, difendi, sopravvivi
4b: Parti da un campo di sopravvissuti e trasformalo in una fortezza. Schiera unità, rinforza le difese e guadagna potenziamenti per la prossima ondata.
4h1: Difendi la base
4p1: Schiera unità e rinforza le difese attorno ai sopravvissuti.
4h2: Pianifica i potenziamenti
4p2: Scegli come investire tra torri, mura e miglioramenti permanenti.
4h3: Affronta la prossima ondata
4p3: Metti alla prova le tue difese contro gli zombi in arrivo.
5s: Qualche coppia e una fattoria che cresce
5b: Un gioco di memoria con una fattoria da curare. Abbina le carte, raccogli risorse, alleva animali e aggiungi edifici man mano che la fattoria cresce.
5h1: Trova le coppie
5p1: Usa la memoria per scoprire le carte uguali.
5h2: Cura la fattoria
5p2: Alleva animali, raccogli i loro prodotti e sviluppa la tenuta.
5h3: Continua a crescere
5p3: Sblocca potenziamenti e progredisci a ogni partita riuscita.
6s: Con una buona memoria si va lontano
6b: Un'idea semplice in un'ambientazione medievale: scopri le carte, ricorda ciò che vedi e trova le coppie. Guadagna monete e usale per il tuo castello.
6h1: Allena la memoria
6p1: Ricorda le carte e scopri le coppie.
6h2: Affronta nuovi livelli
6p2: Avanza tra partite sempre più impegnative.
6h3: Costruisci il castello
6p3: Trasforma le monete in progressi che vanno oltre le carte.
7s: Raccogli lamponi con i rimbalzi e fai crescere la tua fattoria.
7b: Oltre il ponte, da Roman, c’è un forno freddo. Per i primi fagottini gli serve un barattolo della tua marmellata.
7h1: Colpisci le bacche!
7p1: Sul campo cerca i rimbalzi fortunati. Con un solo tiro puoi raccogliere un intero grappolo e battere il tuo record. Bacche e monete servono in fattoria.
7h2: Fai la marmellata!
7p2: Pianta il primo cespuglio nella serra, annaffialo e fai la marmellata. Poi insegna a Varya a mescolarla e a Sam a portare i barattoli oltre il ponte. Il giardino cresce anche quando non ci sei.
7h3: Addobba l’albero!
7p3: Completa gli ordini e apri le strade per la stazione e il molo. Sull’albero in mezzo alla piazza ogni addobbo ha la sua storia.
7v: Costruisci il tuo paese!
7c: Accarezza il gatto!
7o: La primissima versione del gioco
8s: Ancora un tiro solo
8b: Juicy Apple riprende l'idea di Sweet Raspberry, con progressi tutti suoi e uno stile coloratissimo. Inizia una partita e cerca il tuo prossimo bel tiro.
8h1: Mira e spara
8p1: Scegli l'angolo e manda le palline sul campo.
8h2: Fai una partita veloce
8p2: Un arcade semplice per una breve pausa.
8h3: Continua a progredire
8p3: Avanza nel gioco a ogni partita completata.
9s: Ogni scelta racconta una storia
9b: Un aristocratico è scomparso nel villaggio di West-Alben. Nei panni della detective Felicia, indaga sul mistero e conosci le persone che ti circondano. Le tue decisioni influenzano i rapporti e il corso della storia.
9h1: Indaga su un mistero
9p1: Segui Felicia tra i segreti di West-Alben.
9h2: Coltiva relazioni
9p2: Conosci i personaggi e le loro storie d'amore.
9h3: Scegli la tua strada
9p3: Prendi decisioni che danno forma alla storia e al suo finale.
nft: Pagina non trovata
nfe: Un po' fuori dalla mappa
nfa: TORNIAMO
nfb: IN GIOCO
nfp: Questa pagina non esiste. Il tuo prossimo gioco ti aspetta ancora.
nfh: Torna a FuGames
nv: Villaggio dei Lamponi
gv: Fattoria Tycoon
vn: Villaggio dei Lamponi: Fattoria Tycoon
dv: Un simulatore di fattoria accogliente e un tycoon in terza persona. All’inizio ci sono neve, un’aiuola di lamponi e una pentola vuota. Tutto il resto lo costruisci tu!
vs: Raccogli lamponi e costruisci un villaggio innevato con il tuo gatto!
vb: All’inizio ci sono neve, un’aiuola di lamponi e una pentola vuota. Tutto il resto lo costruisci tu!
vh1: Marmellata a fontana!
vp1: Raccogli lamponi, prepara la marmellata e vendila ai vicini. Ogni tanto nella neve cresce un lampone gigante: sollevalo sopra la testa, portalo alla pentola e la marmellata schizzerà come una fontana.
vh2: Costruisci un villaggio!
vp2: Il villaggio cresce sotto i tuoi occhi: mercato, magazzino, serra, ponte sul fiume, molo e ferrovia. Varya cuoce la marmellata, Roman sforna torte, capitan Makar porta le bacche in barca e il mercante Prokhor arriva in volo su una slitta.
vh3: Rossino vola nello spazio!
vp3: Ti piacciono i giochi di gatti? Rossino è sempre con te. Accarezzalo, dagli la panna e mandalo in razzo dalla nonna su Alfa Centauri. Tornerà con dei regali!
vg: Solleva il lampone gigante!
"""

PT = """
avail: Disponível em
droid: Jogar no Android
rustore: Baixar na RuStore
orweb: Ou jogue no navegador
playon: Jogar no {p}
also: Também disponível em
listed: Lá o jogo se chama {n}
inside: Dentro do jogo
2s: Segure a linha
2b: É 1941 e o inimigo não para de chegar. Sua torreta atira sozinha; você decide como gastar os recursos, reforçar a posição e usar as habilidades. Cada tentativa prepara a próxima.
2h1: Melhore com tática
2p1: Aumente o poder de fogo e as defesas no meio da batalha.
2h2: Escolha a hora certa
2p2: Use uma habilidade quando ela puder virar uma onda difícil.
2h3: Volte mais forte
2p3: As melhorias permanentes preparam você para outra tentativa.
3s: Sem parar de andar, sem parar de atirar
3b: Escolha seu tanque, entre na arena e lute pelo controle. Steel Skirmish junta ação direta com tanques e decisões sobre posição, mira e melhorias.
3h1: Domine seu tanque
3p1: Controle o chassi e a torre separadamente para andar e mirar.
3h2: Lute pela posição
3p2: Use o terreno e a blindagem a seu favor.
3h3: Aumente sua coleção
3p3: Conheça tanques diferentes e melhore cada um.
4s: Construa, defenda, sobreviva
4b: Comece com um acampamento de sobreviventes e transforme-o em uma fortaleza. Posicione unidades, reforce as defesas e ganhe melhorias para encarar a próxima onda.
4h1: Defenda sua base
4p1: Posicione unidades e reforce a proteção em volta dos sobreviventes.
4h2: Planeje as melhorias
4p2: Escolha como investir em torres, muros e melhorias permanentes.
4h3: Encare a próxima onda
4p3: Teste suas defesas contra os zumbis que chegam.
5s: Alguns pares e uma fazenda que cresce
5b: Um jogo da memória com uma fazenda para cuidar. Combine cartas, junte recursos, crie animais e construa mais à medida que a fazenda cresce.
5h1: Encontre os pares
5p1: Use a memória para descobrir as cartas iguais.
5h2: Cuide da fazenda
5p2: Crie animais, recolha os produtos e desenvolva sua propriedade.
5h3: Continue crescendo
5p3: Libere melhorias e avance a cada rodada vencida.
6s: Boa memória leva longe
6b: Uma ideia simples em clima medieval: vire as cartas, lembre o que viu e encontre os pares. Ganhe moedas pelo caminho e use-as no seu castelo.
6h1: Treine a memória
6p1: Lembre as cartas e descubra os pares.
6h2: Encare novos níveis
6p2: Avance por rodadas cada vez mais difíceis.
6h3: Construa seu castelo
6p3: Transforme as moedas em um progresso que vai além das cartas.
7s: Colha framboesas com ricochetes e faça sua fazenda crescer.
7b: Além da ponte, o forno do Roman está frio. Para os primeiros pastéizinhos, ele precisa de um pote da sua geleia.
7h1: Acerte as frutinhas!
7p1: No tabuleiro, procure bons ricochetes. Com um só lance, dá para colher um cacho inteiro e bater seu recorde. Frutinhas e moedas vão ajudar na fazenda.
7h2: Faça geleia!
7p2: Plante o primeiro pé na estufa, regue e faça geleia. Depois ensine Varya a mexer a geleia e Sam a levar os potes pela ponte. O jardim cresce até quando você não está.
7h3: Enfeite a árvore!
7p3: Cumpra pedidos e abra os caminhos até a estação e o píer. No pinheiro no meio da praça, cada enfeite tem a sua própria história.
7v: Construa sua vila!
7c: Faça carinho no gato!
7o: A primeira versão do jogo
8s: Só mais um tiro
8b: Juicy Apple parte da ideia de Sweet Raspberry, com progresso próprio e um visual cheio de cor. Comece uma rodada e procure seu próximo bom tiro.
8h1: Mire e atire
8p1: Escolha o ângulo e mande suas bolas pelo campo.
8h2: Jogue uma rodada rápida
8p2: Um arcade simples para uma pausa curta.
8h3: Continue avançando
8p3: Avance no jogo a cada partida completada.
9s: Cada escolha conta uma história
9b: Um aristocrata desapareceu na vila de West-Alben. Na pele da detetive Felicia, investigue o mistério e conheça as pessoas ao seu redor. Suas decisões influenciam as relações e o rumo da história.
9h1: Investigue um mistério
9p1: Siga Felicia pelos segredos de West-Alben.
9h2: Crie relações
9p2: Conheça os personagens e suas histórias de amor.
9h3: Escolha seu caminho
9p3: Tome decisões que moldam a história e o final.
nft: Página não encontrada
nfe: Um pouco fora do mapa
nfa: DE VOLTA
nfb: AO JOGO
nfp: Não encontramos esta página. Seu próximo jogo continua esperando.
nfh: Voltar para FuGames
nv: Vila das Framboesas
gv: Fazenda Tycoon
vn: Vila das Framboesas: Fazenda Tycoon
dv: Um simulador de fazenda aconchegante e um tycoon 3D em terceira pessoa. No começo há só neve, um canteiro e um tacho vazio. Todo o resto você constrói!
vs: Colha framboesas, faça geleia e construa uma vila na neve!
vb: No começo há só neve, um canteiro e um tacho vazio. Todo o resto você constrói!
vh1: Geleia em fonte!
vp1: Colha framboesas, faça geleia e venda aos vizinhos. Às vezes nasce na neve uma framboesa gigante: erga-a acima da cabeça, leve-a ao tacho e a geleia vai jorrar como uma fonte.
vh2: Construa uma vila inteira!
vp2: A vila cresce diante dos seus olhos: feira, depósito, estufa, ponte sobre o rio, píer e ferrovia. Varya faz a geleia, Roman assa tortas, o capitão Makar leva as frutas de barco, e o mercador Prokhor chega voando de trenó.
vh3: Ruivo vai ao espaço!
vp3: Gosta de jogos de gato? O Ruivo está sempre ao seu lado. Faça carinho nele, dê creme de leite e mande-o de foguete para a casa da avó, em Alfa Centauri. Ele volta com presentes!
vg: Erga a framboesa gigante!
"""

TR = """
avail: Platformlar
droid: Android'de oyna
rustore: RuStore'dan indir
orweb: Ya da tarayıcıda oyna
playon: {p} üzerinde oyna
also: Şuralarda da var
listed: Oradaki adı {n}
inside: Oyunda neler var
2s: Hattı tut
2b: Yıl 1941 ve düşman durmadan geliyor. Taretin kendi kendine ateş ediyor; kaynakları neye harcayacağına, mevziyi nasıl güçlendireceğine ve yetenekleri ne zaman kullanacağına sen karar veriyorsun. Her deneme seni bir sonrakine hazırlıyor.
2h1: Taktikle geliştir
2p1: Savaş sürerken ateş gücünü ve savunmanı artır.
2h2: Doğru anı seç
2p2: Zor bir dalgayı lehine çevirecek anda yeteneğini kullan.
2h3: Daha güçlü dön
2p3: Kalıcı geliştirmelerle yeni denemeye hazırlan.
3s: Durma, ateşe devam et
3b: Tankını seç, arenaya gir ve kontrol için savaş. Steel Skirmish doğrudan tank çatışmasını konum, nişan ve geliştirme kararlarıyla birleştiriyor.
3h1: Tankına hâkim ol
3p1: Hareket etmek ve nişan almak için gövdeyi ve tareti ayrı ayrı yönet.
3h2: Konum için savaş
3p2: Araziyi ve zırhını avantaja çevir.
3h3: Koleksiyonunu büyüt
3p3: Farklı tankları keşfet ve onları geliştir.
4s: Kur, savun, hayatta kal
4b: Hayatta kalanların kampıyla başla ve onu bir kaleye dönüştür. Birliklerini yerleştir, savunmanı güçlendir ve sıradaki dalga için geliştirmeler kazan.
4h1: Üssünü savun
4p1: Birliklerini yerleştir ve hayatta kalanların etrafındaki savunmayı güçlendir.
4h2: Geliştirmeleri planla
4p2: Kulelere, duvarlara ve kalıcı geliştirmelere ne kadar ayıracağını seç.
4h3: Sıradaki dalgayı karşıla
4p3: Büyüyen savunmanı yaklaşan zombilere karşı dene.
5s: Birkaç eş, büyüyen bir çiftlik
5b: Bakman gereken bir çiftliği olan hafıza oyunu. Kartları eşleştir, kaynak topla, hayvan yetiştir ve çiftliğin büyüdükçe yeni binalar ekle.
5h1: Eşleri bul
5p1: Hafızanı kullan ve aynı kartları aç.
5h2: Çiftliğine bak
5p2: Hayvan yetiştir, ürünlerini topla ve çiftliğini geliştir.
5h3: Büyümeye devam et
5p3: Geliştirmelerin kilidini aç ve her başarılı turla ilerle.
6s: İyi bir hafıza insanı uzağa götürür
6b: Orta Çağ'da geçen basit bir fikir: kartları aç, gördüğünü aklında tut ve eşleri bul. İlerledikçe altın kazan ve onları kalene harca.
6h1: Hafızanı çalıştır
6p1: Kartları aklında tut ve eşleri bul.
6h2: Yeni bölümlere geç
6p2: Giderek zorlaşan turlarda ilerle.
6h3: Kaleni kur
6p3: Kazandığın altınlar seni kart masasının ötesine taşısın.
7s: Topları sektirip ahududu topla, kış çiftliğini büyüt.
7b: Köprünün ötesinde Roman'ın ocağı soğuk duruyor. İlk börekleri için senin reçelinden bir kavanoza ihtiyacı var.
7h1: Meyveleri vur!
7p1: Tahtada güzel sekmeler yakala. Tek atışla koca bir salkım toplayıp rekorunu kırabilirsin. Meyveler ve altınlar çiftlikte işine yarar.
7h2: Reçel pişir!
7p2: Serada ilk fidanı dik, sula ve reçel kaynat. Sonra Varya'ya reçeli karıştırmayı, Sam'e de kavanozları köprüden geçirmeyi öğret. Sen yokken de bahçe büyür.
7h3: Ağacı süsle!
7p3: Siparişleri tamamla, istasyona ve iskeleye giden yolları aç. Meydandaki çam ağacında her süsün kendi öyküsü var.
7v: Kasabanı büyüt!
7c: Kediyi okşa!
7o: Oyunun ilk sürümü
8s: Son bir atış daha
8b: Juicy Apple, Sweet Raspberry'deki top atma fikrini kendi ilerleme sistemi ve canlı renkleriyle sürdürüyor. Bir tura gir ve sıradaki iyi atışını bul.
8h1: Nişan al ve at
8p1: Açıyı seç ve toplarını alana gönder.
8h2: Hızlı bir tur oyna
8p2: Kısa bir mola için sade bir arcade oyunu.
8h3: İlerlemeye devam et
8p3: Tamamladığın her turla oyunda ilerle.
9s: Her seçim bir hikâye anlatır
9b: West-Alben köyünde bir aristokrat kayboldu. Dedektif Felicia olarak gizemi araştır ve çevrendeki insanları tanı. Kararların ilişkileri ve hikâyenin gidişatını etkiliyor.
9h1: Bir gizemi araştır
9p1: Felicia ile West-Alben'in sırlarının peşine düş.
9h2: İlişkiler kur
9p2: Karakterleri ve aşk hikâyelerini keşfet.
9h3: Kendi yolunu seç
9p3: Dallanan hikâyeyi ve sonunu kararlarınla şekillendir.
nft: Sayfa bulunamadı
nfe: Haritanın biraz dışındasın
nfa: HADİ
nfb: OYUNA DÖNELİM
nfp: Bu sayfa bulunamadı. Sıradaki oyunun hâlâ seni bekliyor.
nfh: FuGames'e dön
nv: Ahududu Köyü
gv: Çiftlik Tycoon
vn: Ahududu Köyü: Çiftlik Tycoon
dv: Sıcacık bir çiftlik oyunu ve üçüncü şahıs bakış açılı bir tycoon. Başta sadece kar, tek bir tarh ve boş bir kazan var. Geri kalan her şeyi sen kuracaksın!
vs: Ahududu topla, reçel yap, kedinle karlı bir köy kur!
vb: Başta sadece kar, tek bir tarh ve boş bir kazan var. Geri kalan her şeyi sen kuracaksın!
vh1: Reçel fışkırıyor!
vp1: Ahududu topla, reçel pişir ve komşulara sat. Bazen karın içinde dev bir ahududu büyür: onu başının üstüne kaldır, kazana taşı, reçel fıskiye gibi fışkırsın.
vh2: Koca bir köy kur!
vp2: Köy gözünün önünde büyür: pazar, depo, sera, nehrin üstünde köprü, iskele ve demiryolu. Varya reçel pişirir, Roman börek yapar, Kaptan Makar meyveyi teknesiyle taşır, Tüccar Prokhor da kanatlı midillinin çektiği kızakla uçarak gelir.
vh3: Tarçın uzaya uçuyor!
vp3: Kedi oyunlarını sever misin? Tarçın hep yanında. Onu sev, kaymak ver ve roketle Alfa Centauri'deki ninesine gönder. Hediyelerle döner!
vg: Dev ahududuyu kaldır!
"""

GAMES = {"en": EN, "de": DE, "es": ES, "fr": FR, "it": IT, "pt": PT, "tr": TR}
