#!/usr/bin/env python3
"""Builds the support and privacy pages in every language the game speaks.

    python3 build.py

Writes <lang>/index.html and <lang>/privacy.html for each language, and the two pages at the
root, which send the visitor to the page in their browser's language (or the one they chose).
"""
import os, re

SITE = 'https://alycwb.github.io/match-site/'
MAIL = 'match@alysoft.com.br'
APPLE = 'https://www.apple.com/legal/privacy/'
ORDER = ['en', 'pt', 'es', 'fr', 'de', 'zh', 'ja', 'ko']
DOTS = ['#ff1a2e', '#1450ff', '#ffe000', '#00d94a']
SHOTS = ['shot-menu.jpg', 'shot-hidden.jpg', 'shot-ice.jpg', 'shot-sizes.jpg']

T = {}

T['en'] = dict(
    html='en', name='English',
    s_title='Match: Water Sort — Support',
    s_desc='Match: Water Sort, a colour-sorting puzzle for Apple TV, iPhone, iPad and Mac. How to play, help, FAQ and contact.',
    og_title='Match: Water Sort — pour, sort, match',
    og_desc='200 hand-picked levels of glossy colour sorting, with hidden layers, ice and tubes of every size.',
    tag='Pour. Sort. Match.',
    tag2='A colour-sorting puzzle for Apple TV, iPhone, iPad and Mac',
    how='How to play', help='Help &amp; FAQ', help_short='Help', contact='Contact',
    h_intro='Every colour in its own tube',
    intro='Pour glossy liquids from tube to tube until each one holds a single colour. Easy to learn, and hard to put down: every level is hand-picked to be a little more clever than the one before.',
    cards=[
        ('200 levels', 'Waves of ten levels that climb gently and end in a harder challenge. Every level has a solution, and everyone plays the same boards.'),
        ('Four kinds of puzzles', 'The classic pour, then hidden layers, frozen tubes and tubes of different sizes, each one taught by its first level.'),
        ('Made for the big screen', 'Play from the couch with the Siri Remote, or by touch on iPhone and iPad. On a Mac it works with the mouse.'),
        ('Eight languages', 'English, Portuguese, Spanish, French, German, Chinese, Japanese and Korean, following your device.'),
    ],
    alts=['The levels menu on the TV', 'Hidden layers marked with a question mark', 'A tube frozen in ice', 'Tubes of three, four and five layers'],
    steps=[
        ('Pick a tube.', 'Choose a tube to lift it. On the Apple TV, swipe on the remote to move the light and click to choose; the arrows on the ring jump to the next tube.'),
        ('Pour it.', 'Choose another tube that is empty or has the same colour on top. The top colour pours in, as much as fits.'),
        ('Finish the tubes.', 'A tube that holds every layer of one colour gets its cork. Cork every colour to finish the level.'),
        ('Earn stars.', 'Finish in few moves for three stars; the goal is shown at the top right.'),
    ],
    blocks=[
        ('1–50 · Classic', 'Sort the colours, more of them as you go.'),
        ('51–100 · Hidden layers', 'Layers marked “?” show their colour when they reach the top.'),
        ('101–150 · Ice', 'A frozen tube thaws after you finish the number of tubes shown on it.'),
        ('151–200 · Sizes', 'Tubes of 3, 4 and 5 layers. A small tube never finishes — keep it for spare.'),
    ],
    help_sub='Everything you need to keep the colours flowing.',
    faq=[
        ('What are credits for?', '<p>Credits pay for helps. Restart is always free.</p><table><tr><th>Help</th><th>Cost</th></tr><tr><td>Undo</td><td>The first undo in each game is free, then 1 credit each</td></tr><tr><td>Hint (shows the next pour)</td><td>2 credits</td></tr><tr><td>+1 Tube (one extra empty tube)</td><td>5 credits</td></tr></table><p>Hint and +1 Tube limit that level to two stars.</p>'),
        ('How do I earn credits?', '<p>You start with 3 credits. The first time you finish a level with three stars and without any help (no Undo, Hint or +1 Tube), you get a reward: every tenth level gives 3 credits, and the other levels spin a reel for 1 credit. The coins on the reel are your chance — after each miss there is one more coin, so a win is never far away. You can also buy credit packs in the shop.</p>'),
        ('“No way out!” — what does it mean?', '<p>The game checks every move: when the tubes can no longer be sorted, it tells you at once. Undo the last move, restart, or add a tube.</p>'),
        ('Is my progress saved?', '<p>Yes, after every pour. Close the app at any time and you come back to the same tubes.</p>'),
        ('Are my credits shared between my devices?', '<p>No. Credits and progress are kept on each device. Credits you buy are delivered to the device where you bought them.</p>'),
        ('A purchase didn’t arrive.', '<p>Open the game again on the same device, with an internet connection: unfinished purchases are delivered when the app starts. If it still doesn’t arrive, write to us with the date of the purchase.</p>'),
        ('How do I change the language?', '<p>Match follows your device’s language. To choose another, open <b>Options</b> on the main screen and choose <b>Language</b>.</p>'),
        ('How do I turn the sound or music off?', '<p>Open <b>Options</b> on the main screen.</p>'),
        ('How do I go back to the levels?', '<p>On the Apple TV, press <kbd>Menu</kbd> (or <kbd>Back</kbd>) on the Siri Remote. On iPhone, iPad and Mac, use the levels button in the top corner.</p>'),
        ('Something isn’t working right.', '<p>Close Match and open it again. If the problem persists, write to us below with your device model and system version — we read every message.</p>'),
    ],
    talk_h='Talk to us', talk_p='Questions, ideas or a bug that slipped through? We’d love to hear from you.', subject='Match support',
    foot='Match: Water Sort for Apple TV, iPhone, iPad and Mac', privacy='Privacy Policy', support='Support', language='Language',
    p_title='Match: Water Sort — Privacy Policy',
    p_desc='Privacy Policy for Match: Water Sort (Apple TV, iPhone, iPad and Mac). The app collects no personal data.',
    pill='✓ No data collected', p_h1='Privacy Policy', p_date='Effective date: December 7, 2026',
    p_intro='Match: Water Sort (“the app”) is a puzzle game for Apple TV, iPhone, iPad and Mac made by Alysoft. The short version is simple: <b>the app does not collect, send to any server, sell or share any personal data.</b>',
    p_secs=[
        ('Information we collect', 'None. The app has no accounts and no servers. It does not ask for your email, location, contacts, photos or any other personal information.'),
        ('Information stored on your device', 'The app keeps, <b>only on your device</b>, your progress (stars and the level in play), your settings (sound, music and language) and your credit balance, stored in the device’s keychain so purchased credits are not lost if the app is reinstalled. This data never leaves your device and is not linked to you.'),
        ('Analytics, advertising and tracking', 'The app contains no advertising, no analytics or tracking tools and no third-party SDKs. It does not track you across apps or websites.'),
        ('Purchases', 'Credit packs are in-app purchases made through the App Store. Payments are processed entirely by Apple; we never receive your payment details. Apple’s handling of your information is described in <a href="{apple}" rel="noopener">Apple’s Privacy Policy</a>.'),
        ('Children', 'The app is suitable for all ages and does not knowingly collect any information from anyone, including children under 13.'),
        ('Crash reports', 'If you have chosen to share analytics with app developers in your device settings, Apple may provide us with anonymous crash reports. They contain no personal information and are used only to fix bugs.'),
        ('Changes to this policy', 'If this policy ever changes, the new version will be posted on this page with a new effective date.'),
        ('Contact', 'Questions about privacy? Write to <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

T['pt'] = dict(
    html='pt-BR', name='Português',
    s_title='Match: Water Sort — Suporte',
    s_desc='Match: Water Sort, um quebra-cabeça de separar cores para Apple TV, iPhone, iPad e Mac. Como jogar, ajuda, dúvidas frequentes e contato.',
    og_title='Match: Water Sort — despeje, separe, combine',
    og_desc='200 níveis escolhidos a dedo para separar cores brilhantes, com camadas escondidas, gelo e tubos de todos os tamanhos.',
    tag='Despeje. Separe. Combine.',
    tag2='Um quebra-cabeça de separar cores para Apple TV, iPhone, iPad e Mac',
    how='Como jogar', help='Ajuda e dúvidas', help_short='Ajuda', contact='Contato',
    h_intro='Cada cor no seu tubo',
    intro='Despeje líquidos brilhantes de um tubo para outro até cada um ter uma cor só. Fácil de aprender e difícil de largar: cada nível foi escolhido para ser um pouco mais esperto que o anterior.',
    cards=[
        ('200 níveis', 'Ondas de dez níveis que sobem aos poucos e terminam num desafio mais difícil. Todo nível tem solução, e todo mundo joga os mesmos tabuleiros.'),
        ('Quatro tipos de quebra-cabeça', 'O clássico, depois camadas escondidas, tubos congelados e tubos de tamanhos diferentes, cada um ensinado no seu primeiro nível.'),
        ('Feito para a tela grande', 'Jogue do sofá com o Siri Remote, ou pelo toque no iPhone e no iPad. No Mac, funciona com o mouse.'),
        ('Oito idiomas', 'Português, inglês, espanhol, francês, alemão, chinês, japonês e coreano, seguindo o seu aparelho.'),
    ],
    alts=['O menu de níveis na TV', 'Camadas escondidas marcadas com um ponto de interrogação', 'Um tubo preso no gelo', 'Tubos de três, quatro e cinco camadas'],
    steps=[
        ('Escolha um tubo.', 'Escolha um tubo para levantá-lo. Na Apple TV, deslize no controle para mover a luz e clique para escolher; as setas do anel pulam para o próximo tubo.'),
        ('Despeje.', 'Escolha outro tubo que esteja vazio ou tenha a mesma cor no topo. A cor de cima é despejada, o quanto couber.'),
        ('Complete os tubos.', 'Um tubo com todas as camadas de uma cor ganha a sua rolha. Feche todas as cores para terminar o nível.'),
        ('Ganhe estrelas.', 'Termine com poucas jogadas para ganhar três estrelas; a meta aparece no canto de cima, à direita.'),
    ],
    blocks=[
        ('1–50 · Clássico', 'Separe as cores, cada vez mais delas.'),
        ('51–100 · Camadas escondidas', 'Camadas marcadas com “?” mostram a cor quando chegam ao topo.'),
        ('101–150 · Gelo', 'Um tubo congelado derrete depois que você completa o número de tubos mostrado nele.'),
        ('151–200 · Tamanhos', 'Tubos de 3, 4 e 5 camadas. Um tubo pequeno nunca se completa — guarde-o como reserva.'),
    ],
    help_sub='Tudo o que você precisa para as cores continuarem fluindo.',
    faq=[
        ('Para que servem os créditos?', '<p>Os créditos pagam as ajudas. Reiniciar é sempre grátis.</p><table><tr><th>Ajuda</th><th>Custo</th></tr><tr><td>Desfazer</td><td>O primeiro desfazer de cada partida é grátis, depois 1 crédito cada</td></tr><tr><td>Dica (mostra a próxima jogada)</td><td>2 créditos</td></tr><tr><td>+1 Tubo (um tubo vazio a mais)</td><td>5 créditos</td></tr></table><p>Dica e +1 Tubo limitam o nível a duas estrelas.</p>'),
        ('Como ganho créditos?', '<p>Você começa com 3 créditos. Na primeira vez que termina um nível com três estrelas e sem nenhuma ajuda (sem Desfazer, Dica ou +1 Tubo), ganha um prêmio: a cada dez níveis, 3 créditos; nos outros níveis, uma roleta gira valendo 1 crédito. As moedas na roleta são a sua chance — a cada erro aparece mais uma moeda, então o prêmio nunca fica longe. Você também pode comprar pacotes de créditos na loja.</p>'),
        ('“Sem saída!” — o que significa?', '<p>O jogo confere cada jogada: quando os tubos não podem mais ser separados, ele avisa na hora. Desfaça a última jogada, reinicie ou adicione um tubo.</p>'),
        ('Meu progresso fica salvo?', '<p>Sim, a cada jogada. Feche o app quando quiser e você volta para os mesmos tubos.</p>'),
        ('Meus créditos são compartilhados entre meus aparelhos?', '<p>Não. Créditos e progresso ficam em cada aparelho. Os créditos comprados são entregues no aparelho onde foram comprados.</p>'),
        ('Uma compra não chegou.', '<p>Abra o jogo de novo no mesmo aparelho, com internet: compras pendentes são entregues quando o app abre. Se ainda assim não chegar, escreva para nós com a data da compra.</p>'),
        ('Como mudo o idioma?', '<p>O Match segue o idioma do seu aparelho. Para escolher outro, abra <b>Opções</b> na tela principal e escolha <b>Idioma</b>.</p>'),
        ('Como desligo o som ou a música?', '<p>Abra <b>Opções</b> na tela principal.</p>'),
        ('Como volto para os níveis?', '<p>Na Apple TV, aperte <kbd>Menu</kbd> (ou <kbd>Voltar</kbd>) no Siri Remote. No iPhone, iPad e Mac, use o botão de níveis no canto de cima.</p>'),
        ('Algo não está funcionando direito.', '<p>Feche o Match e abra de novo. Se o problema continuar, escreva para nós abaixo com o modelo do aparelho e a versão do sistema — lemos todas as mensagens.</p>'),
    ],
    talk_h='Fale com a gente', talk_p='Dúvidas, ideias ou um bug que escapou? Vamos adorar ouvir você.', subject='Suporte Match',
    foot='Match: Water Sort para Apple TV, iPhone, iPad e Mac', privacy='Política de Privacidade', support='Suporte', language='Idioma',
    p_title='Match: Water Sort — Política de Privacidade',
    p_desc='Política de Privacidade do Match: Water Sort (Apple TV, iPhone, iPad e Mac). O app não coleta nenhum dado pessoal.',
    pill='✓ Nenhum dado coletado', p_h1='Política de Privacidade', p_date='Em vigor desde 7 de dezembro de 2026',
    p_intro='O Match: Water Sort (“o app”) é um jogo de quebra-cabeça para Apple TV, iPhone, iPad e Mac feito pela Alysoft. A versão curta é simples: <b>o app não coleta, não envia para nenhum servidor, não vende e não compartilha nenhum dado pessoal.</b>',
    p_secs=[
        ('Informações que coletamos', 'Nenhuma. O app não tem contas nem servidores. Ele não pede o seu e-mail, localização, contatos, fotos ou qualquer outra informação pessoal.'),
        ('Informações guardadas no seu aparelho', 'O app guarda, <b>somente no seu aparelho</b>, o seu progresso (estrelas e o nível em andamento), as suas configurações (som, música e idioma) e o seu saldo de créditos, guardado no chaveiro (keychain) do aparelho para que os créditos comprados não se percam se o app for reinstalado. Esses dados nunca saem do seu aparelho e não são associados a você.'),
        ('Análise, publicidade e rastreamento', 'O app não tem publicidade, ferramentas de análise ou rastreamento, nem SDKs de terceiros. Ele não rastreia você em outros apps ou sites.'),
        ('Compras', 'Os pacotes de créditos são compras dentro do app feitas pela App Store. Os pagamentos são processados inteiramente pela Apple; nunca recebemos os seus dados de pagamento. O tratamento das suas informações pela Apple está descrito na <a href="{apple}" rel="noopener">Política de Privacidade da Apple</a>.'),
        ('Crianças', 'O app é adequado para todas as idades e não coleta intencionalmente nenhuma informação de ninguém, incluindo crianças menores de 13 anos.'),
        ('Relatórios de falhas', 'Se você escolheu compartilhar análises com desenvolvedores nos ajustes do aparelho, a Apple pode nos enviar relatórios de falhas anônimos. Eles não contêm informações pessoais e são usados somente para corrigir erros.'),
        ('Mudanças nesta política', 'Se esta política mudar, a nova versão será publicada nesta página com uma nova data de vigência.'),
        ('Contato', 'Dúvidas sobre privacidade? Escreva para <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

T['es'] = dict(
    html='es', name='Español',
    s_title='Match: Water Sort — Soporte',
    s_desc='Match: Water Sort, un rompecabezas de ordenar colores para Apple TV, iPhone, iPad y Mac. Cómo jugar, ayuda, preguntas frecuentes y contacto.',
    og_title='Match: Water Sort — vierte, ordena, combina',
    og_desc='200 niveles escogidos a mano para ordenar colores brillantes, con capas ocultas, hielo y tubos de todos los tamaños.',
    tag='Vierte. Ordena. Combina.',
    tag2='Un rompecabezas de ordenar colores para Apple TV, iPhone, iPad y Mac',
    how='Cómo jugar', help='Ayuda y preguntas', help_short='Ayuda', contact='Contacto',
    h_intro='Cada color en su tubo',
    intro='Vierte líquidos brillantes de un tubo a otro hasta que cada uno tenga un solo color. Fácil de aprender y difícil de soltar: cada nivel está escogido para ser un poco más ingenioso que el anterior.',
    cards=[
        ('200 niveles', 'Oleadas de diez niveles que suben poco a poco y terminan en un desafío más difícil. Todos los niveles tienen solución, y todo el mundo juega los mismos tableros.'),
        ('Cuatro tipos de rompecabezas', 'El clásico, luego capas ocultas, tubos congelados y tubos de distintos tamaños, cada uno enseñado en su primer nivel.'),
        ('Hecho para la pantalla grande', 'Juega desde el sofá con el Siri Remote, o con el dedo en iPhone y iPad. En el Mac funciona con el ratón.'),
        ('Ocho idiomas', 'Español, inglés, portugués, francés, alemán, chino, japonés y coreano, según tu dispositivo.'),
    ],
    alts=['El menú de niveles en la TV', 'Capas ocultas marcadas con un signo de interrogación', 'Un tubo atrapado en el hielo', 'Tubos de tres, cuatro y cinco capas'],
    steps=[
        ('Elige un tubo.', 'Elige un tubo para levantarlo. En el Apple TV, desliza en el mando para mover la luz y haz clic para elegir; las flechas del anillo saltan al siguiente tubo.'),
        ('Viértelo.', 'Elige otro tubo que esté vacío o tenga el mismo color arriba. El color de arriba se vierte, todo lo que quepa.'),
        ('Completa los tubos.', 'Un tubo con todas las capas de un color recibe su corcho. Tapa todos los colores para terminar el nivel.'),
        ('Gana estrellas.', 'Termina con pocas jugadas para ganar tres estrellas; la meta aparece arriba a la derecha.'),
    ],
    blocks=[
        ('1–50 · Clásico', 'Ordena los colores, cada vez más.'),
        ('51–100 · Capas ocultas', 'Las capas marcadas con «?» muestran su color al llegar arriba.'),
        ('101–150 · Hielo', 'Un tubo congelado se derrite cuando completas el número de tubos que muestra.'),
        ('151–200 · Tamaños', 'Tubos de 3, 4 y 5 capas. Un tubo pequeño nunca se completa: guárdalo de reserva.'),
    ],
    help_sub='Todo lo que necesitas para que los colores sigan fluyendo.',
    faq=[
        ('¿Para qué sirven los créditos?', '<p>Los créditos pagan las ayudas. Reiniciar siempre es gratis.</p><table><tr><th>Ayuda</th><th>Costo</th></tr><tr><td>Deshacer</td><td>El primer deshacer de cada partida es gratis, después 1 crédito cada uno</td></tr><tr><td>Pista (muestra la siguiente jugada)</td><td>2 créditos</td></tr><tr><td>+1 tubo (un tubo vacío extra)</td><td>5 créditos</td></tr></table><p>Pista y +1 tubo limitan ese nivel a dos estrellas.</p>'),
        ('¿Cómo gano créditos?', '<p>Empiezas con 3 créditos. La primera vez que terminas un nivel con tres estrellas y sin ninguna ayuda (sin Deshacer, Pista ni +1 tubo), recibes un premio: cada décimo nivel da 3 créditos, y en los demás niveles gira una ruleta que vale 1 crédito. Las monedas de la ruleta son tu probabilidad: después de cada fallo aparece una moneda más, así que el premio nunca está lejos. También puedes comprar paquetes de créditos en la tienda.</p>'),
        ('«¡Sin salida!»: ¿qué significa?', '<p>El juego revisa cada jugada: cuando los tubos ya no se pueden ordenar, te avisa al momento. Deshaz la última jugada, reinicia o añade un tubo.</p>'),
        ('¿Se guarda mi progreso?', '<p>Sí, después de cada jugada. Cierra la app cuando quieras y volverás a los mismos tubos.</p>'),
        ('¿Mis créditos se comparten entre mis dispositivos?', '<p>No. Los créditos y el progreso se guardan en cada dispositivo. Los créditos que compras se entregan en el dispositivo donde los compraste.</p>'),
        ('Una compra no llegó.', '<p>Abre el juego otra vez en el mismo dispositivo, con conexión a internet: las compras pendientes se entregan al abrir la app. Si aun así no llega, escríbenos con la fecha de la compra.</p>'),
        ('¿Cómo cambio el idioma?', '<p>Match sigue el idioma de tu dispositivo. Para elegir otro, abre <b>Opciones</b> en la pantalla principal y elige <b>Idioma</b>.</p>'),
        ('¿Cómo apago el sonido o la música?', '<p>Abre <b>Opciones</b> en la pantalla principal.</p>'),
        ('¿Cómo vuelvo a los niveles?', '<p>En el Apple TV, pulsa <kbd>Menu</kbd> (o <kbd>Atrás</kbd>) en el Siri Remote. En iPhone, iPad y Mac, usa el botón de niveles de la esquina superior.</p>'),
        ('Algo no funciona bien.', '<p>Cierra Match y vuelve a abrirlo. Si el problema sigue, escríbenos abajo con el modelo de tu dispositivo y la versión del sistema: leemos todos los mensajes.</p>'),
    ],
    talk_h='Escríbenos', talk_p='¿Dudas, ideas o un error que se nos escapó? Nos encantará saber de ti.', subject='Soporte Match',
    foot='Match: Water Sort para Apple TV, iPhone, iPad y Mac', privacy='Política de privacidad', support='Soporte', language='Idioma',
    p_title='Match: Water Sort — Política de privacidad',
    p_desc='Política de privacidad de Match: Water Sort (Apple TV, iPhone, iPad y Mac). La app no recopila ningún dato personal.',
    pill='✓ No se recopilan datos', p_h1='Política de privacidad', p_date='Fecha de entrada en vigor: 7 de diciembre de 2026',
    p_intro='Match: Water Sort («la app») es un juego de rompecabezas para Apple TV, iPhone, iPad y Mac creado por Alysoft. En pocas palabras: <b>la app no recopila, no envía a ningún servidor, no vende ni comparte ningún dato personal.</b>',
    p_secs=[
        ('Información que recopilamos', 'Ninguna. La app no tiene cuentas ni servidores. No te pide tu correo, ubicación, contactos, fotos ni ninguna otra información personal.'),
        ('Información guardada en tu dispositivo', 'La app guarda, <b>solo en tu dispositivo</b>, tu progreso (estrellas y el nivel en curso), tus ajustes (sonido, música e idioma) y tu saldo de créditos, guardado en el llavero del dispositivo para que los créditos comprados no se pierdan si reinstalas la app. Estos datos nunca salen de tu dispositivo y no están vinculados a ti.'),
        ('Análisis, publicidad y seguimiento', 'La app no contiene publicidad, herramientas de análisis o seguimiento ni SDK de terceros. No te sigue en otras apps ni sitios web.'),
        ('Compras', 'Los paquetes de créditos son compras dentro de la app hechas a través del App Store. Apple procesa todos los pagos; nunca recibimos tus datos de pago. El tratamiento de tu información por parte de Apple se describe en la <a href="{apple}" rel="noopener">Política de privacidad de Apple</a>.'),
        ('Niños', 'La app es apta para todas las edades y no recopila a sabiendas ninguna información de nadie, incluidos los menores de 13 años.'),
        ('Informes de fallos', 'Si elegiste compartir análisis con los desarrolladores en los ajustes de tu dispositivo, Apple puede enviarnos informes de fallos anónimos. No contienen información personal y solo se usan para corregir errores.'),
        ('Cambios en esta política', 'Si esta política cambia, la nueva versión se publicará en esta página con una nueva fecha de entrada en vigor.'),
        ('Contacto', '¿Preguntas sobre privacidad? Escribe a <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

T['fr'] = dict(
    html='fr', name='Français',
    s_title='Match: Water Sort — Assistance',
    s_desc='Match: Water Sort, un puzzle de tri de couleurs pour Apple TV, iPhone, iPad et Mac. Comment jouer, aide, questions fréquentes et contact.',
    og_title='Match: Water Sort — versez, triez, assortissez',
    og_desc='200 niveaux choisis avec soin pour trier des couleurs brillantes, avec des couches cachées, de la glace et des tubes de toutes les tailles.',
    tag='Versez. Triez. Assortissez.',
    tag2='Un puzzle de tri de couleurs pour Apple TV, iPhone, iPad et Mac',
    how='Comment jouer', help='Aide et FAQ', help_short='Aide', contact='Contact',
    h_intro='Chaque couleur dans son tube',
    intro='Versez des liquides brillants d’un tube à l’autre jusqu’à ce que chacun ne contienne qu’une seule couleur. Facile à apprendre, difficile à lâcher : chaque niveau est choisi pour être un peu plus malin que le précédent.',
    cards=[
        ('200 niveaux', 'Des vagues de dix niveaux qui montent doucement et se terminent par un défi plus difficile. Chaque niveau a une solution, et tout le monde joue les mêmes plateaux.'),
        ('Quatre sortes de puzzles', 'Le versement classique, puis les couches cachées, les tubes gelés et les tubes de tailles différentes, chacun présenté dans son premier niveau.'),
        ('Fait pour le grand écran', 'Jouez depuis le canapé avec la Siri Remote, ou au toucher sur iPhone et iPad. Sur Mac, il se joue à la souris.'),
        ('Huit langues', 'Français, anglais, portugais, espagnol, allemand, chinois, japonais et coréen, selon la langue de votre appareil.'),
    ],
    alts=['Le menu des niveaux sur la TV', 'Des couches cachées marquées d’un point d’interrogation', 'Un tube pris dans la glace', 'Des tubes de trois, quatre et cinq couches'],
    steps=[
        ('Choisissez un tube.', 'Choisissez un tube pour le soulever. Sur l’Apple TV, balayez la télécommande pour déplacer la lumière et cliquez pour choisir ; les flèches de l’anneau sautent au tube suivant.'),
        ('Versez.', 'Choisissez un autre tube vide ou qui a la même couleur en haut. La couleur du dessus s’y verse, autant qu’il en tient.'),
        ('Terminez les tubes.', 'Un tube qui contient toutes les couches d’une couleur reçoit son bouchon. Bouchez toutes les couleurs pour finir le niveau.'),
        ('Gagnez des étoiles.', 'Finissez en peu de coups pour obtenir trois étoiles ; l’objectif est affiché en haut à droite.'),
    ],
    blocks=[
        ('1–50 · Classique', 'Triez les couleurs, de plus en plus nombreuses.'),
        ('51–100 · Couches cachées', 'Les couches marquées « ? » révèlent leur couleur quand elles arrivent en haut.'),
        ('101–150 · Glace', 'Un tube gelé fond une fois que vous avez terminé le nombre de tubes indiqué dessus.'),
        ('151–200 · Tailles', 'Des tubes de 3, 4 et 5 couches. Un petit tube ne se termine jamais : gardez-le en réserve.'),
    ],
    help_sub='Tout ce qu’il faut pour que les couleurs continuent de couler.',
    faq=[
        ('À quoi servent les crédits ?', '<p>Les crédits paient les aides. Recommencer est toujours gratuit.</p><table><tr><th>Aide</th><th>Coût</th></tr><tr><td>Défaire</td><td>Le premier « Défaire » de chaque partie est gratuit, ensuite 1 crédit chacun</td></tr><tr><td>Indice (montre le prochain versement)</td><td>2 crédits</td></tr><tr><td>+1 tube (un tube vide en plus)</td><td>5 crédits</td></tr></table><p>Indice et +1 tube limitent ce niveau à deux étoiles.</p>'),
        ('Comment gagner des crédits ?', '<p>Vous commencez avec 3 crédits. La première fois que vous terminez un niveau avec trois étoiles et sans aucune aide (ni Défaire, ni Indice, ni +1 tube), vous recevez une récompense : chaque dixième niveau rapporte 3 crédits, et les autres niveaux font tourner une roulette qui vaut 1 crédit. Les pièces sur la roulette sont votre chance : après chaque échec, il y a une pièce de plus, donc la victoire n’est jamais loin. Vous pouvez aussi acheter des packs de crédits dans la boutique.</p>'),
        ('« Aucune issue ! » — qu’est-ce que ça veut dire ?', '<p>Le jeu vérifie chaque coup : quand les tubes ne peuvent plus être triés, il vous prévient tout de suite. Défaites le dernier coup, recommencez ou ajoutez un tube.</p>'),
        ('Ma progression est-elle sauvegardée ?', '<p>Oui, après chaque versement. Fermez l’app quand vous voulez : vous retrouverez les mêmes tubes.</p>'),
        ('Mes crédits sont-ils partagés entre mes appareils ?', '<p>Non. Les crédits et la progression restent sur chaque appareil. Les crédits achetés sont livrés sur l’appareil où vous les avez achetés.</p>'),
        ('Un achat n’est pas arrivé.', '<p>Rouvrez le jeu sur le même appareil, avec une connexion internet : les achats en attente sont livrés au lancement de l’app. S’il n’arrive toujours pas, écrivez-nous en indiquant la date de l’achat.</p>'),
        ('Comment changer la langue ?', '<p>Match suit la langue de votre appareil. Pour en choisir une autre, ouvrez <b>Options</b> sur l’écran principal et choisissez <b>Langue</b>.</p>'),
        ('Comment couper le son ou la musique ?', '<p>Ouvrez <b>Options</b> sur l’écran principal.</p>'),
        ('Comment revenir aux niveaux ?', '<p>Sur l’Apple TV, appuyez sur <kbd>Menu</kbd> (ou <kbd>Retour</kbd>) sur la Siri Remote. Sur iPhone, iPad et Mac, utilisez le bouton des niveaux dans le coin supérieur.</p>'),
        ('Quelque chose ne fonctionne pas bien.', '<p>Fermez Match et rouvrez-le. Si le problème persiste, écrivez-nous ci-dessous avec le modèle de votre appareil et la version du système : nous lisons tous les messages.</p>'),
    ],
    talk_h='Écrivez-nous', talk_p='Une question, une idée ou un bug qui nous a échappé ? Nous serons ravis de vous lire.', subject='Assistance Match',
    foot='Match: Water Sort pour Apple TV, iPhone, iPad et Mac', privacy='Politique de confidentialité', support='Assistance', language='Langue',
    p_title='Match: Water Sort — Politique de confidentialité',
    p_desc='Politique de confidentialité de Match: Water Sort (Apple TV, iPhone, iPad et Mac). L’app ne collecte aucune donnée personnelle.',
    pill='✓ Aucune donnée collectée', p_h1='Politique de confidentialité', p_date='Date d’entrée en vigueur : 7 décembre 2026',
    p_intro='Match: Water Sort (« l’app ») est un jeu de puzzle pour Apple TV, iPhone, iPad et Mac créé par Alysoft. En bref : <b>l’app ne collecte, n’envoie à aucun serveur, ne vend ni ne partage aucune donnée personnelle.</b>',
    p_secs=[
        ('Informations que nous collectons', 'Aucune. L’app n’a ni comptes ni serveurs. Elle ne vous demande ni e-mail, ni position, ni contacts, ni photos, ni aucune autre information personnelle.'),
        ('Informations conservées sur votre appareil', 'L’app conserve, <b>uniquement sur votre appareil</b>, votre progression (étoiles et niveau en cours), vos réglages (son, musique et langue) et votre solde de crédits, stocké dans le trousseau de l’appareil pour que les crédits achetés ne soient pas perdus si l’app est réinstallée. Ces données ne quittent jamais votre appareil et ne sont pas liées à vous.'),
        ('Analyse, publicité et suivi', 'L’app ne contient ni publicité, ni outils d’analyse ou de suivi, ni SDK tiers. Elle ne vous suit pas sur d’autres apps ou sites web.'),
        ('Achats', 'Les packs de crédits sont des achats intégrés effectués via l’App Store. Les paiements sont entièrement traités par Apple ; nous ne recevons jamais vos informations de paiement. Le traitement de vos informations par Apple est décrit dans la <a href="{apple}" rel="noopener">Politique de confidentialité d’Apple</a>.'),
        ('Enfants', 'L’app convient à tous les âges et ne collecte sciemment aucune information auprès de quiconque, y compris les enfants de moins de 13 ans.'),
        ('Rapports de plantage', 'Si vous avez choisi de partager les analyses avec les développeurs dans les réglages de votre appareil, Apple peut nous fournir des rapports de plantage anonymes. Ils ne contiennent aucune information personnelle et servent uniquement à corriger des bugs.'),
        ('Modifications de cette politique', 'Si cette politique change, la nouvelle version sera publiée sur cette page avec une nouvelle date d’entrée en vigueur.'),
        ('Contact', 'Une question sur la confidentialité ? Écrivez à <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

T['de'] = dict(
    html='de', name='Deutsch',
    s_title='Match: Water Sort — Support',
    s_desc='Match: Water Sort, ein Farbsortier-Puzzle für Apple TV, iPhone, iPad und Mac. Spielanleitung, Hilfe, FAQ und Kontakt.',
    og_title='Match: Water Sort — gießen, sortieren, matchen',
    og_desc='200 handverlesene Level mit glänzenden Farben zum Sortieren, mit versteckten Schichten, Eis und Röhrchen in allen Größen.',
    tag='Gießen. Sortieren. Matchen.',
    tag2='Ein Farbsortier-Puzzle für Apple TV, iPhone, iPad und Mac',
    how='So wird gespielt', help='Hilfe &amp; FAQ', help_short='Hilfe', contact='Kontakt',
    h_intro='Jede Farbe in ihr eigenes Röhrchen',
    intro='Gieß glänzende Flüssigkeiten von Röhrchen zu Röhrchen, bis jedes nur noch eine Farbe enthält. Schnell gelernt und schwer aus der Hand zu legen: Jedes Level ist so ausgewählt, dass es ein bisschen kniffliger ist als das vorige.',
    cards=[
        ('200 Level', 'Wellen aus zehn Leveln, die sanft ansteigen und mit einer schwierigeren Herausforderung enden. Jedes Level ist lösbar, und alle spielen dieselben Aufgaben.'),
        ('Vier Arten von Rätseln', 'Das klassische Umgießen, dann versteckte Schichten, gefrorene Röhrchen und Röhrchen in verschiedenen Größen – jede Neuheit wird in ihrem ersten Level erklärt.'),
        ('Für den großen Bildschirm gemacht', 'Spiel vom Sofa aus mit der Siri Remote oder per Touch auf iPhone und iPad. Auf dem Mac funktioniert es mit der Maus.'),
        ('Acht Sprachen', 'Deutsch, Englisch, Portugiesisch, Spanisch, Französisch, Chinesisch, Japanisch und Koreanisch – passend zu deinem Gerät.'),
    ],
    alts=['Das Levelmenü auf dem Fernseher', 'Versteckte Schichten mit Fragezeichen', 'Ein Röhrchen im Eis', 'Röhrchen mit drei, vier und fünf Schichten'],
    steps=[
        ('Wähl ein Röhrchen.', 'Wähl ein Röhrchen, um es anzuheben. Auf dem Apple TV wischst du auf der Fernbedienung, um das Licht zu bewegen, und klickst zum Auswählen; die Pfeile am Ring springen zum nächsten Röhrchen.'),
        ('Gieß um.', 'Wähl ein anderes Röhrchen, das leer ist oder oben dieselbe Farbe hat. Die oberste Farbe fließt hinein, so viel hineinpasst.'),
        ('Mach die Röhrchen fertig.', 'Ein Röhrchen mit allen Schichten einer Farbe bekommt seinen Korken. Verkorke alle Farben, um das Level zu schaffen.'),
        ('Sammle Sterne.', 'Schaffe das Level mit wenigen Zügen für drei Sterne; das Ziel steht oben rechts.'),
    ],
    blocks=[
        ('1–50 · Klassisch', 'Sortiere die Farben – es werden immer mehr.'),
        ('51–100 · Versteckte Schichten', 'Mit „?“ markierte Schichten zeigen ihre Farbe, sobald sie oben ankommen.'),
        ('101–150 · Eis', 'Ein gefrorenes Röhrchen taut auf, wenn du so viele Röhrchen fertig hast, wie darauf steht.'),
        ('151–200 · Größen', 'Röhrchen mit 3, 4 und 5 Schichten. Ein kleines Röhrchen wird nie fertig – nutze es als Reserve.'),
    ],
    help_sub='Alles, damit die Farben weiter fließen.',
    faq=[
        ('Wofür sind Credits da?', '<p>Mit Credits bezahlst du Hilfen. Neustart ist immer gratis.</p><table><tr><th>Hilfe</th><th>Kosten</th></tr><tr><td>Zurück</td><td>Das erste Zurück in jedem Spiel ist gratis, danach je 1 Credit</td></tr><tr><td>Tipp (zeigt den nächsten Zug)</td><td>2 Credits</td></tr><tr><td>+1 Röhrchen (ein zusätzliches leeres Röhrchen)</td><td>5 Credits</td></tr></table><p>Tipp und +1 Röhrchen begrenzen das Level auf zwei Sterne.</p>'),
        ('Wie bekomme ich Credits?', '<p>Du startest mit 3 Credits. Wenn du ein Level zum ersten Mal mit drei Sternen und ganz ohne Hilfe schaffst (kein Zurück, kein Tipp, kein +1 Röhrchen), gibt es eine Belohnung: Jedes zehnte Level bringt 3 Credits, bei den anderen Leveln dreht sich eine Walze um 1 Credit. Die Münzen auf der Walze sind deine Chance – nach jeder Niete kommt eine Münze dazu, ein Gewinn ist also nie weit weg. Im Shop kannst du außerdem Credit-Pakete kaufen.</p>'),
        ('„Kein Ausweg!“ – was bedeutet das?', '<p>Das Spiel prüft jeden Zug: Wenn sich die Röhrchen nicht mehr sortieren lassen, sagt es dir das sofort. Nimm den letzten Zug zurück, starte neu oder füge ein Röhrchen hinzu.</p>'),
        ('Wird mein Fortschritt gespeichert?', '<p>Ja, nach jedem Zug. Schließ die App, wann du willst – du kommst zu denselben Röhrchen zurück.</p>'),
        ('Werden meine Credits zwischen meinen Geräten geteilt?', '<p>Nein. Credits und Fortschritt bleiben auf dem jeweiligen Gerät. Gekaufte Credits werden auf dem Gerät gutgeschrieben, auf dem du sie gekauft hast.</p>'),
        ('Ein Kauf ist nicht angekommen.', '<p>Öffne das Spiel noch einmal auf demselben Gerät, mit Internetverbindung: Offene Käufe werden beim Start der App gutgeschrieben. Wenn er dann immer noch fehlt, schreib uns mit dem Datum des Kaufs.</p>'),
        ('Wie ändere ich die Sprache?', '<p>Match folgt der Sprache deines Geräts. Um eine andere zu wählen, öffne <b>Optionen</b> auf dem Hauptbildschirm und wähle <b>Sprache</b>.</p>'),
        ('Wie schalte ich Ton oder Musik aus?', '<p>Öffne <b>Optionen</b> auf dem Hauptbildschirm.</p>'),
        ('Wie komme ich zurück zu den Leveln?', '<p>Auf dem Apple TV drückst du <kbd>Menu</kbd> (oder <kbd>Zurück</kbd>) auf der Siri Remote. Auf iPhone, iPad und Mac nutzt du die Level-Taste in der oberen Ecke.</p>'),
        ('Etwas funktioniert nicht richtig.', '<p>Schließ Match und öffne es erneut. Wenn das Problem bleibt, schreib uns unten mit Gerätemodell und Systemversion – wir lesen jede Nachricht.</p>'),
    ],
    talk_h='Schreib uns', talk_p='Fragen, Ideen oder ein Fehler, der uns durchgerutscht ist? Wir freuen uns auf deine Nachricht.', subject='Match Support',
    foot='Match: Water Sort für Apple TV, iPhone, iPad und Mac', privacy='Datenschutzerklärung', support='Support', language='Sprache',
    p_title='Match: Water Sort — Datenschutzerklärung',
    p_desc='Datenschutzerklärung für Match: Water Sort (Apple TV, iPhone, iPad und Mac). Die App erhebt keine personenbezogenen Daten.',
    pill='✓ Keine Daten erhoben', p_h1='Datenschutzerklärung', p_date='Gültig ab: 7. Dezember 2026',
    p_intro='Match: Water Sort („die App“) ist ein Puzzlespiel für Apple TV, iPhone, iPad und Mac von Alysoft. Kurz gesagt: <b>Die App erhebt keine personenbezogenen Daten, sendet sie an keinen Server, verkauft sie nicht und gibt sie nicht weiter.</b>',
    p_secs=[
        ('Welche Daten wir erheben', 'Keine. Die App hat keine Konten und keine Server. Sie fragt nicht nach deiner E-Mail-Adresse, deinem Standort, deinen Kontakten, Fotos oder anderen persönlichen Informationen.'),
        ('Daten auf deinem Gerät', 'Die App speichert <b>nur auf deinem Gerät</b> deinen Fortschritt (Sterne und das laufende Level), deine Einstellungen (Ton, Musik und Sprache) und dein Credit-Guthaben – Letzteres im Schlüsselbund des Geräts, damit gekaufte Credits bei einer Neuinstallation nicht verloren gehen. Diese Daten verlassen dein Gerät nie und werden nicht mit dir verknüpft.'),
        ('Analyse, Werbung und Tracking', 'Die App enthält keine Werbung, keine Analyse- oder Tracking-Tools und keine SDKs von Drittanbietern. Sie verfolgt dich nicht über andere Apps oder Websites hinweg.'),
        ('Käufe', 'Credit-Pakete sind In-App-Käufe über den App Store. Zahlungen werden vollständig von Apple abgewickelt; wir erhalten deine Zahlungsdaten nie. Wie Apple mit deinen Informationen umgeht, steht in der <a href="{apple}" rel="noopener">Datenschutzrichtlinie von Apple</a>.'),
        ('Kinder', 'Die App ist für alle Altersgruppen geeignet und erhebt wissentlich keine Informationen von irgendjemandem, auch nicht von Kindern unter 13 Jahren.'),
        ('Absturzberichte', 'Wenn du in den Einstellungen deines Geräts der Weitergabe von Analysedaten an Entwickler zugestimmt hast, kann Apple uns anonyme Absturzberichte zur Verfügung stellen. Sie enthalten keine persönlichen Informationen und dienen nur der Fehlerbehebung.'),
        ('Änderungen dieser Erklärung', 'Falls sich diese Erklärung ändert, wird die neue Fassung mit neuem Gültigkeitsdatum auf dieser Seite veröffentlicht.'),
        ('Kontakt', 'Fragen zum Datenschutz? Schreib an <a href="mailto:{mail}">{mail}</a>.'),
    ],
)

T['zh'] = dict(
    html='zh-Hans', name='中文',
    s_title='Match: Water Sort — 支持',
    s_desc='Match: Water Sort，一款适用于 Apple TV、iPhone、iPad 和 Mac 的颜色分类益智游戏。玩法、帮助、常见问题和联系方式。',
    og_title='Match: Water Sort — 倒水、分色、配对',
    og_desc='200 个精心挑选的关卡，分类亮丽的颜色，还有隐藏层、冰冻和各种大小的试管。',
    tag='倒水 · 分色 · 配对',
    tag2='适用于 Apple TV、iPhone、iPad 和 Mac 的颜色分类益智游戏',
    how='玩法', help='帮助与常见问题', help_short='帮助', contact='联系我们',
    h_intro='每种颜色各归其管',
    intro='把亮丽的液体从一个试管倒进另一个试管，直到每个试管只剩一种颜色。上手容易，停下很难：每一关都经过挑选，比上一关更巧妙一点。',
    cards=[
        ('200 个关卡', '每十关为一波，难度平缓上升，最后以一个更难的挑战收尾。每一关都有解，所有人玩的都是同样的关卡。'),
        ('四种玩法', '经典倒水，之后是隐藏层、冰冻试管和不同大小的试管，每种新玩法都会在它的第一关中教你。'),
        ('为大屏幕打造', '用 Siri Remote 在沙发上玩，或在 iPhone 和 iPad 上触控游玩。在 Mac 上可以用鼠标。'),
        ('八种语言', '中文、英语、葡萄牙语、西班牙语、法语、德语、日语和韩语，跟随你的设备语言。'),
    ],
    alts=['电视上的关卡菜单', '标有问号的隐藏层', '被冰冻住的试管', '三层、四层和五层的试管'],
    steps=[
        ('选一个试管。', '选择一个试管把它拿起来。在 Apple TV 上，在遥控器上滑动来移动光标，按下即可选择；光环上的箭头会跳到下一个试管。'),
        ('倒进去。', '再选一个空试管，或顶部颜色相同的试管。顶部的颜色会倒进去，能装多少倒多少。'),
        ('装满试管。', '装齐一种颜色所有层的试管会盖上软木塞。把每种颜色都盖上，就完成本关。'),
        ('赢得星星。', '用较少的步数完成即可获得三颗星；目标显示在右上角。'),
    ],
    blocks=[
        ('1–50 · 经典', '分类颜色，颜色会越来越多。'),
        ('51–100 · 隐藏层', '标有“?”的层到达顶部时会显示颜色。'),
        ('101–150 · 冰冻', '完成冰上显示数量的试管后，冰冻的试管就会融化。'),
        ('151–200 · 大小', '3 层、4 层和 5 层的试管。小试管永远装不满——留着备用吧。'),
    ],
    help_sub='让颜色继续流动所需的一切。',
    faq=[
        ('金币有什么用？', '<p>金币用来支付帮助。重来始终免费。</p><table><tr><th>帮助</th><th>费用</th></tr><tr><td>撤销</td><td>每局第一次撤销免费，之后每次 1 金币</td></tr><tr><td>提示（显示下一步）</td><td>2 金币</td></tr><tr><td>+1 试管（多一个空试管）</td><td>5 金币</td></tr></table><p>使用提示或 +1 试管后，该关最多获得两颗星。</p>'),
        ('怎样获得金币？', '<p>开始时你有 3 金币。第一次以三颗星且不使用任何帮助（不撤销、不用提示、不加试管）完成某一关时，你会获得奖励：每第十关奖励 3 金币，其他关卡则转动转盘，赢取 1 金币。转盘上的金币就是你的机会——每次没中，就多一枚金币，所以奖励总是近在眼前。你也可以在商店购买金币包。</p>'),
        ('“无路可走！”是什么意思？', '<p>游戏会检查每一步：当试管再也无法分好时，它会立即提醒你。撤销上一步、重来，或者加一个试管。</p>'),
        ('我的进度会保存吗？', '<p>会的，每倒一次就保存一次。随时关闭应用，回来时还是同样的试管。</p>'),
        ('我的金币会在设备之间同步吗？', '<p>不会。金币和进度保存在各自的设备上。购买的金币会发放到购买时使用的设备上。</p>'),
        ('购买的内容没有到账。', '<p>在同一台设备上联网后重新打开游戏：未完成的购买会在应用启动时发放。如果仍未到账，请写信给我们并注明购买日期。</p>'),
        ('怎样更改语言？', '<p>Match 跟随设备的语言。若要选择其他语言，请在主屏幕打开<b>选项</b>，然后选择<b>语言</b>。</p>'),
        ('怎样关闭音效或音乐？', '<p>在主屏幕打开<b>选项</b>。</p>'),
        ('怎样返回关卡列表？', '<p>在 Apple TV 上，按 Siri Remote 上的 <kbd>Menu</kbd>（或<kbd>返回</kbd>）键。在 iPhone、iPad 和 Mac 上，使用顶部角落的关卡按钮。</p>'),
        ('有些地方不正常。', '<p>关闭 Match 后重新打开。如果问题仍然存在，请写信给我们，并附上设备型号和系统版本——每封邮件我们都会阅读。</p>'),
    ],
    talk_h='联系我们', talk_p='有问题、想法，或发现了漏网的错误？我们很乐意听到你的声音。', subject='Match 支持',
    foot='Match: Water Sort，适用于 Apple TV、iPhone、iPad 和 Mac', privacy='隐私政策', support='支持', language='语言',
    p_title='Match: Water Sort — 隐私政策',
    p_desc='Match: Water Sort（Apple TV、iPhone、iPad 和 Mac）的隐私政策。本应用不收集任何个人数据。',
    pill='✓ 不收集任何数据', p_h1='隐私政策', p_date='生效日期：2026年12月7日',
    p_intro='Match: Water Sort（“本应用”）是 Alysoft 为 Apple TV、iPhone、iPad 和 Mac 开发的益智游戏。简而言之：<b>本应用不收集任何个人数据，不将其发送到任何服务器，也不出售或分享。</b>',
    p_secs=[
        ('我们收集的信息', '无。本应用没有账户，也没有服务器。它不会询问你的电子邮件、位置、通讯录、照片或任何其他个人信息。'),
        ('保存在你设备上的信息', '本应用<b>仅在你的设备上</b>保存你的进度（星星和正在进行的关卡）、你的设置（音效、音乐和语言）以及金币余额。金币余额保存在设备的钥匙串中，这样重新安装应用后购买的金币也不会丢失。这些数据从不离开你的设备，也不会与你关联。'),
        ('分析、广告和跟踪', '本应用不含广告、分析或跟踪工具，也不含第三方 SDK。它不会在其他应用或网站上跟踪你。'),
        ('购买', '金币包是通过 App Store 进行的应用内购买。付款完全由 Apple 处理，我们从不会收到你的付款信息。Apple 如何处理你的信息，请参阅 <a href="{apple}" rel="noopener">Apple 隐私政策</a>。'),
        ('儿童', '本应用适合所有年龄段，不会有意收集任何人的信息，包括 13 岁以下的儿童。'),
        ('崩溃报告', '如果你在设备设置中选择与应用开发者共享分析数据，Apple 可能会向我们提供匿名的崩溃报告。报告不含任何个人信息，仅用于修复错误。'),
        ('本政策的变更', '如果本政策有所变更，新版本将发布在本页面，并注明新的生效日期。'),
        ('联系方式', '对隐私有疑问？请写信至 <a href="mailto:{mail}">{mail}</a>。'),
    ],
)

T['ja'] = dict(
    html='ja', name='日本語',
    s_title='Match: Water Sort — サポート',
    s_desc='Match: Water Sort は Apple TV、iPhone、iPad、Mac 向けの色分けパズルです。遊び方、ヘルプ、よくある質問、お問い合わせ。',
    og_title='Match: Water Sort — 注いで、分けて、そろえよう',
    og_desc='厳選された 200 レベルでつややかな色を仕分け。隠れた層、氷、いろいろなサイズの試験管も登場します。',
    tag='注いで。分けて。そろえよう。',
    tag2='Apple TV、iPhone、iPad、Mac 向けの色分けパズル',
    how='遊び方', help='ヘルプとよくある質問', help_short='ヘルプ', contact='お問い合わせ',
    h_intro='どの色も、自分の試験管へ',
    intro='つややかな液体を試験管から試験管へ注ぎ、それぞれを1色だけにしましょう。覚えるのはかんたん、でもやめられない。どのレベルも、前のレベルより少しだけ手ごわくなるように選ばれています。',
    cards=[
        ('200 レベル', '10 レベルごとの波でゆるやかに難しくなり、最後は手ごわいチャレンジ。どのレベルにも解き方があり、みんな同じ盤面で遊びます。'),
        ('4種類のパズル', 'おなじみの注ぎ分けに加えて、隠れた層、凍った試験管、サイズの違う試験管。どれも最初のレベルで遊び方を教えます。'),
        ('大画面のために', 'ソファから Siri Remote で、iPhone や iPad ではタッチで遊べます。Mac ではマウスで操作できます。'),
        ('8つの言語', '日本語、英語、ポルトガル語、スペイン語、フランス語、ドイツ語、中国語、韓国語。デバイスの言語に合わせて表示します。'),
    ],
    alts=['テレビに表示されたレベルメニュー', '「?」マークの付いた隠れた層', '氷に閉じ込められた試験管', '3層・4層・5層の試験管'],
    steps=[
        ('試験管を選ぶ。', '試験管を選ぶと持ち上がります。Apple TV ではリモコンをスワイプして光を動かし、クリックで選びます。リングの矢印で次の試験管へジャンプできます。'),
        ('注ぐ。', '空の試験管か、いちばん上が同じ色の試験管を選びます。上の色が、入るだけ注がれます。'),
        ('試験管を完成させる。', '1色の層がすべてそろった試験管にはコルクの栓がされます。すべての色に栓をするとクリアです。'),
        ('星を集める。', '少ない手数でクリアすると星3つ。目標は右上に表示されます。'),
    ],
    blocks=[
        ('1–50 · クラシック', '色を仕分けよう。色はだんだん増えていきます。'),
        ('51–100 · 隠れた層', '「?」の層は、いちばん上に来ると色がわかります。'),
        ('101–150 · 氷', '凍った試験管は、氷に表示された数の試験管を完成させると溶けます。'),
        ('151–200 · サイズ', '3層・4層・5層の試験管。小さな試験管は完成しないので、予備として使いましょう。'),
    ],
    help_sub='色を流れ続けさせるために必要なことをまとめました。',
    faq=[
        ('コインは何に使いますか？', '<p>コインはお助け機能に使います。「やり直し」はいつでも無料です。</p><table><tr><th>お助け</th><th>コスト</th></tr><tr><td>戻す</td><td>各ゲームの最初の1回は無料、その後は1回 1 コイン</td></tr><tr><td>ヒント（次の一手を表示）</td><td>2 コイン</td></tr><tr><td>+1 試験管（空の試験管を1本追加）</td><td>5 コイン</td></tr></table><p>ヒントと +1 試験管を使うと、そのレベルは星2つまでになります。</p>'),
        ('コインはどうやって手に入れますか？', '<p>最初に 3 コインがもらえます。レベルを初めて星3つ、しかもお助けなし（「戻す」「ヒント」「+1 試験管」を使わない）でクリアすると、ごほうびがあります。10 の倍数のレベルでは 3 コイン、それ以外のレベルではリールが回って 1 コインのチャンス。リールのコインの数が当たりの確率で、はずれるたびにコインが1枚増えるので、当たりはすぐそこです。ショップでコインパックを買うこともできます。</p>'),
        ('「手詰まり！」とはどういう意味ですか？', '<p>ゲームは一手ごとにチェックしていて、試験管をもう仕分けられなくなるとすぐに知らせます。最後の一手を戻すか、やり直すか、試験管を追加しましょう。</p>'),
        ('進行状況は保存されますか？', '<p>はい、注ぐたびに保存されます。いつアプリを閉じても、同じ試験管から再開できます。</p>'),
        ('コインはデバイス間で共有されますか？', '<p>いいえ。コインと進行状況はそれぞれのデバイスに保存されます。購入したコインは、購入したデバイスに届きます。</p>'),
        ('購入したものが届きません。', '<p>インターネットに接続した状態で、同じデバイスでゲームをもう一度開いてください。未完了の購入はアプリの起動時に届きます。それでも届かない場合は、購入日を添えてご連絡ください。</p>'),
        ('言語を変えるには？', '<p>Match はデバイスの言語に合わせて表示します。別の言語にするには、メイン画面で<b>オプション</b>を開き、<b>言語</b>を選んでください。</p>'),
        ('効果音や音楽をオフにするには？', '<p>メイン画面で<b>オプション</b>を開いてください。</p>'),
        ('レベル一覧に戻るには？', '<p>Apple TV では Siri Remote の <kbd>Menu</kbd>（または<kbd>戻る</kbd>）ボタンを押します。iPhone、iPad、Mac では上の角にあるレベルボタンを使います。</p>'),
        ('うまく動きません。', '<p>Match を閉じて、もう一度開いてください。それでも直らない場合は、デバイスの機種とシステムのバージョンを添えて、下のアドレスまでご連絡ください。すべてのメッセージに目を通しています。</p>'),
    ],
    talk_h='お問い合わせ', talk_p='ご質問、アイデア、見つけたバグなど、お気軽にお寄せください。', subject='Match サポート',
    foot='Match: Water Sort（Apple TV、iPhone、iPad、Mac 対応）', privacy='プライバシーポリシー', support='サポート', language='言語',
    p_title='Match: Water Sort — プライバシーポリシー',
    p_desc='Match: Water Sort（Apple TV、iPhone、iPad、Mac）のプライバシーポリシー。本アプリは個人データを一切収集しません。',
    pill='✓ データの収集なし', p_h1='プライバシーポリシー', p_date='施行日：2026年12月7日',
    p_intro='Match: Water Sort（以下「本アプリ」）は、Alysoft が提供する Apple TV、iPhone、iPad、Mac 向けのパズルゲームです。要点はシンプルです。<b>本アプリは、個人データを収集することも、サーバーに送信することも、販売や共有をすることもありません。</b>',
    p_secs=[
        ('収集する情報', 'ありません。本アプリにはアカウントもサーバーもありません。メールアドレス、位置情報、連絡先、写真、その他の個人情報を求めることはありません。'),
        ('デバイスに保存される情報', '本アプリは、<b>お使いのデバイスにのみ</b>、進行状況（星とプレイ中のレベル）、設定（効果音、音楽、言語）、コインの残高を保存します。コインの残高はデバイスのキーチェーンに保存されるため、アプリを再インストールしても購入したコインは失われません。これらのデータがデバイスの外に出ることはなく、あなたと結び付けられることもありません。'),
        ('分析、広告、トラッキング', '本アプリには広告、分析ツールやトラッキングツール、サードパーティの SDK は含まれていません。他のアプリや Web サイトをまたいであなたを追跡することはありません。'),
        ('購入', 'コインパックは App Store を通じたアプリ内課金です。支払いはすべて Apple が処理し、私たちが支払い情報を受け取ることはありません。Apple による情報の取り扱いについては、<a href="{apple}" rel="noopener">Apple のプライバシーポリシー</a>をご覧ください。'),
        ('お子さま', '本アプリはすべての年齢の方に適しており、13 歳未満のお子さまを含め、どなたからも意図的に情報を収集することはありません。'),
        ('クラッシュレポート', 'デバイスの設定で App デベロッパと解析データを共有することを選択している場合、Apple から匿名のクラッシュレポートが提供されることがあります。個人情報は含まれず、不具合の修正にのみ使用します。'),
        ('本ポリシーの変更', '本ポリシーを変更する場合は、新しい施行日とともにこのページに掲載します。'),
        ('お問い合わせ', 'プライバシーに関するご質問は <a href="mailto:{mail}">{mail}</a> までご連絡ください。'),
    ],
)

T['ko'] = dict(
    html='ko', name='한국어',
    s_title='Match: Water Sort — 지원',
    s_desc='Match: Water Sort는 Apple TV, iPhone, iPad, Mac용 색깔 분류 퍼즐입니다. 플레이 방법, 도움말, 자주 묻는 질문, 문의.',
    og_title='Match: Water Sort — 붓고, 나누고, 맞추세요',
    og_desc='엄선한 200개 레벨에서 반짝이는 색을 분류하세요. 숨겨진 층, 얼음, 다양한 크기의 튜브도 있어요.',
    tag='붓고. 나누고. 맞추고.',
    tag2='Apple TV, iPhone, iPad, Mac용 색깔 분류 퍼즐',
    how='플레이 방법', help='도움말 및 FAQ', help_short='도움말', contact='문의',
    h_intro='모든 색을 제자리 튜브로',
    intro='반짝이는 액체를 튜브에서 튜브로 부어 각 튜브에 한 가지 색만 남도록 하세요. 배우기는 쉽고 멈추기는 어려워요. 모든 레벨은 이전 레벨보다 조금 더 영리하도록 골랐어요.',
    cards=[
        ('200개 레벨', '10개 레벨씩 이어지는 웨이브가 조금씩 어려워지다가 더 어려운 도전으로 끝나요. 모든 레벨에는 해답이 있고, 모두가 같은 판을 플레이해요.'),
        ('네 가지 퍼즐', '기본 붓기에 이어 숨겨진 층, 얼어붙은 튜브, 크기가 다른 튜브가 나와요. 각각 첫 레벨에서 방법을 알려 줘요.'),
        ('큰 화면을 위해', '소파에서 Siri Remote로, iPhone과 iPad에서는 터치로 플레이하세요. Mac에서는 마우스로 할 수 있어요.'),
        ('8개 언어', '한국어, 영어, 포르투갈어, 스페인어, 프랑스어, 독일어, 중국어, 일본어를 기기 언어에 맞춰 보여 줘요.'),
    ],
    alts=['TV에 표시된 레벨 메뉴', '물음표가 표시된 숨겨진 층', '얼음에 갇힌 튜브', '3층, 4층, 5층 튜브'],
    steps=[
        ('튜브를 고르세요.', '튜브를 고르면 들어 올려져요. Apple TV에서는 리모컨을 쓸어서 빛을 움직이고 클릭해서 고르세요. 링의 화살표를 누르면 다음 튜브로 이동해요.'),
        ('부으세요.', '비어 있거나 맨 위가 같은 색인 다른 튜브를 고르세요. 맨 위의 색이 들어갈 수 있는 만큼 부어져요.'),
        ('튜브를 완성하세요.', '한 색의 모든 층이 모인 튜브에는 코르크 마개가 씌워져요. 모든 색에 마개를 씌우면 레벨 완료!'),
        ('별을 모으세요.', '적은 이동으로 끝내면 별 세 개를 받아요. 목표는 오른쪽 위에 표시돼요.'),
    ],
    blocks=[
        ('1–50 · 클래식', '색을 분류하세요. 색은 점점 늘어나요.'),
        ('51–100 · 숨겨진 층', '“?”가 표시된 층은 맨 위에 오면 색이 드러나요.'),
        ('101–150 · 얼음', '얼어붙은 튜브는 얼음에 표시된 수만큼 튜브를 완성하면 녹아요.'),
        ('151–200 · 크기', '3층, 4층, 5층 튜브. 작은 튜브는 완성되지 않으니 예비로 쓰세요.'),
    ],
    help_sub='색이 계속 흐르도록 필요한 모든 것.',
    faq=[
        ('코인은 어디에 쓰나요?', '<p>코인으로 도움 기능을 써요. 다시 시작은 언제나 무료예요.</p><table><tr><th>도움</th><th>비용</th></tr><tr><td>되돌리기</td><td>게임마다 첫 되돌리기는 무료, 그다음부터는 1회 1코인</td></tr><tr><td>힌트(다음 이동 보기)</td><td>2코인</td></tr><tr><td>+1 튜브(빈 튜브 하나 추가)</td><td>5코인</td></tr></table><p>힌트나 +1 튜브를 쓰면 그 레벨은 별 두 개까지만 받을 수 있어요.</p>'),
        ('코인은 어떻게 얻나요?', '<p>처음에 3코인으로 시작해요. 어떤 레벨을 처음으로 별 세 개, 그리고 도움 없이(되돌리기, 힌트, +1 튜브 없이) 끝내면 보상을 받아요. 10번째 레벨마다 3코인을 주고, 나머지 레벨에서는 릴이 돌아가 1코인에 도전해요. 릴 위의 코인 수가 당첨 확률이고, 꽝이 나올 때마다 코인이 하나씩 늘어나니 당첨은 금방이에요. 상점에서 코인 팩을 살 수도 있어요.</p>'),
        ('“막혔어요!”는 무슨 뜻인가요?', '<p>게임은 이동할 때마다 확인해요. 더 이상 튜브를 분류할 수 없으면 바로 알려 줘요. 마지막 이동을 되돌리거나, 다시 시작하거나, 튜브를 추가하세요.</p>'),
        ('진행 상황이 저장되나요?', '<p>네, 부을 때마다 저장돼요. 언제든 앱을 닫아도 같은 튜브로 돌아와요.</p>'),
        ('코인이 기기 간에 공유되나요?', '<p>아니요. 코인과 진행 상황은 기기마다 따로 저장돼요. 구매한 코인은 구매한 기기로 지급돼요.</p>'),
        ('구매한 항목이 들어오지 않았어요.', '<p>인터넷에 연결된 상태에서 같은 기기로 게임을 다시 열어 주세요. 완료되지 않은 구매는 앱이 시작될 때 지급돼요. 그래도 들어오지 않으면 구매 날짜를 적어 저희에게 메일을 보내 주세요.</p>'),
        ('언어는 어떻게 바꾸나요?', '<p>Match는 기기 언어를 따라가요. 다른 언어를 고르려면 메인 화면에서 <b>옵션</b>을 열고 <b>언어</b>를 고르세요.</p>'),
        ('효과음이나 음악은 어떻게 끄나요?', '<p>메인 화면에서 <b>옵션</b>을 여세요.</p>'),
        ('레벨 목록으로 어떻게 돌아가나요?', '<p>Apple TV에서는 Siri Remote의 <kbd>Menu</kbd>(또는 <kbd>뒤로</kbd>) 버튼을 누르세요. iPhone, iPad, Mac에서는 위쪽 모서리의 레벨 버튼을 쓰세요.</p>'),
        ('뭔가 제대로 작동하지 않아요.', '<p>Match를 닫았다가 다시 여세요. 문제가 계속되면 기기 모델과 시스템 버전을 적어 아래 주소로 메일을 보내 주세요. 모든 메시지를 읽고 있어요.</p>'),
    ],
    talk_h='문의하기', talk_p='질문, 아이디어, 저희가 놓친 버그가 있나요? 언제든 들려주세요.', subject='Match 지원',
    foot='Match: Water Sort · Apple TV, iPhone, iPad, Mac용', privacy='개인정보 처리방침', support='지원', language='언어',
    p_title='Match: Water Sort — 개인정보 처리방침',
    p_desc='Match: Water Sort(Apple TV, iPhone, iPad, Mac)의 개인정보 처리방침. 이 앱은 개인 데이터를 수집하지 않습니다.',
    pill='✓ 수집하는 데이터 없음', p_h1='개인정보 처리방침', p_date='시행일: 2026년 12월 7일',
    p_intro='Match: Water Sort(이하 “앱”)는 Alysoft가 만든 Apple TV, iPhone, iPad, Mac용 퍼즐 게임입니다. 요약하면 간단합니다. <b>이 앱은 어떤 개인 데이터도 수집하지 않으며, 서버로 보내거나 판매하거나 공유하지 않습니다.</b>',
    p_secs=[
        ('수집하는 정보', '없습니다. 이 앱에는 계정도 서버도 없습니다. 이메일, 위치, 연락처, 사진 등 어떤 개인 정보도 요청하지 않습니다.'),
        ('기기에 저장되는 정보', '이 앱은 <b>사용자의 기기에만</b> 진행 상황(별과 진행 중인 레벨), 설정(효과음, 음악, 언어), 코인 잔액을 저장합니다. 코인 잔액은 기기의 키체인에 저장되어 앱을 다시 설치해도 구매한 코인이 사라지지 않습니다. 이 데이터는 기기 밖으로 나가지 않으며 사용자와 연결되지 않습니다.'),
        ('분석, 광고 및 추적', '이 앱에는 광고, 분석 또는 추적 도구, 서드파티 SDK가 없습니다. 다른 앱이나 웹사이트에서 사용자를 추적하지 않습니다.'),
        ('구매', '코인 팩은 App Store를 통한 앱 내 구입입니다. 결제는 전적으로 Apple이 처리하며, 저희는 결제 정보를 받지 않습니다. Apple의 정보 처리 방식은 <a href="{apple}" rel="noopener">Apple 개인정보 처리방침</a>에 설명되어 있습니다.'),
        ('아동', '이 앱은 모든 연령에 적합하며, 13세 미만 아동을 포함하여 누구의 정보도 의도적으로 수집하지 않습니다.'),
        ('충돌 보고서', '기기 설정에서 앱 개발자와 분석 정보를 공유하도록 선택한 경우, Apple이 익명의 충돌 보고서를 저희에게 제공할 수 있습니다. 여기에는 개인 정보가 포함되지 않으며 버그 수정에만 사용됩니다.'),
        ('방침 변경', '이 방침이 변경되면 새로운 시행일과 함께 이 페이지에 게시합니다.'),
        ('문의', '개인정보에 관한 질문은 <a href="mailto:{mail}">{mail}</a>로 보내 주세요.'),
    ],
)


# French puts a no-break space before ? ! : ; and inside « »
NBSP = ' '
def french(s):
    if isinstance(s, str):
        s = re.sub(r' ([?!:;»])', NBSP + r'\1', s)
        return s.replace('« ', '«' + NBSP)
    if isinstance(s, list):
        return [french(x) for x in s]
    if isinstance(s, tuple):
        return tuple(french(x) for x in s)
    return s
T['fr'] = {k: french(v) for k, v in T['fr'].items()}


def fill(s):
    return s.replace('{mail}', MAIL).replace('{apple}', APPLE)


def head(t, lang, page, title, desc, extra=''):
    path = '' if page == 'index' else 'privacy.html'
    alts = '\n'.join(f'<link rel="alternate" hreflang="{T[l]["html"]}" href="{SITE}{l}/{path}">' for l in ORDER)
    return f'''<!doctype html>
<html lang="{t['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{extra}<meta name="theme-color" content="#0b1150">
<link rel="canonical" href="{SITE}{lang}/{path}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<link rel="icon" href="../img/favicon.png"><link rel="apple-touch-icon" href="../img/apple-touch-icon.png">
<link rel="stylesheet" href="../style.css">
</head>
<body>
'''


GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.6 3.9 5.8 3.9 9.5s-1.3 6.9-3.9 9.5M12 2.5C9.4 5.1 8.1 8.3 8.1 12s1.3 6.9 3.9 9.5"/></svg>'


def picker(t, lang):
    opts = ''.join(f'<option value="{l}"{" selected" if l == lang else ""}>{T[l]["name"]}</option>' for l in ORDER)
    return f'<label class="langpick" title="{t["language"]}">{GLOBE}<select class="lang" aria-label="{t["language"]}">{opts}</select></label>'


def footer(t, lang, page, links):
    path = '' if page == 'index' else 'privacy.html'
    cur = ' aria-current="page"'
    langs = ' '.join(
        f'<a href="../{l}/{path}" hreflang="{T[l]["html"]}" lang="{T[l]["html"]}" data-lang="{l}"{cur if l == lang else ""}>{T[l]["name"]}</a>'
        for l in ORDER)
    return f'''<footer>
  © 2026 Alysoft · {t['foot']} · {links}
  <nav class="langs" aria-label="{t['language']}">{langs}</nav>
</footer>
<script>
(function () {{
  function keep(l) {{ try {{ localStorage.setItem('match.lang', l); }} catch (e) {{}} }}
  var s = document.querySelector('select.lang');
  if (s) s.addEventListener('change', function () {{ keep(s.value); location.href = '../' + s.value + '/{path}' + location.hash; }});
  document.querySelectorAll('a[data-lang]').forEach(function (a) {{ a.addEventListener('click', function () {{ keep(a.dataset.lang); }}); }});
}})();
</script>
</body>
</html>
'''


def index_page(lang):
    t = T[lang]
    og = (f'<meta property="og:title" content="{t["og_title"]}">\n'
          f'<meta property="og:description" content="{t["og_desc"]}">\n'
          f'<meta property="og:image" content="{SITE}img/shot-menu.jpg">\n')
    cards = '\n'.join(f'    <div class="card"><div class="dot" style="background:{DOTS[i]}"></div><h3>{h}</h3><p>{p}</p></div>'
                      for i, (h, p) in enumerate(t['cards']))
    shots = '\n'.join(f'    <img src="../img/{SHOTS[i]}" alt="{a}" loading="lazy">' for i, a in enumerate(t['alts']))
    steps = '\n'.join(f'    <li><b>{b}</b><br>{s}</li>' for b, s in t['steps'])
    blocks = '\n'.join(f'    <div><b>{b}</b>{s}</div>' for b, s in t['blocks'])
    faq = '\n\n'.join(f'  <details{" open" if i == 0 else ""}><summary>{q}</summary>\n    {a}</details>'
                      for i, (q, a) in enumerate(t['faq']))
    subject = t['subject'].replace(' ', '%20')
    body = f'''<header class="hero">
  <div class="langbar">{picker(t, lang)}</div>
  <div class="hero-inner">
    <img class="logo" src="../img/logo.png" alt="Match">
    <p class="tag">{t['tag']}</p>
    <p class="tag2">{t['tag2']}</p>
    <div class="btns">
      <a class="btn" href="#how">{t['how']}</a>
      <a class="btn alt" href="#help">{t['help']}</a>
      <a class="btn alt" href="#contact">{t['contact']}</a>
    </div>
  </div>
</header>

<main>
<section class="wrap">
  <h2>{t['h_intro']}</h2>
  <p class="sub">{t['intro']}</p>
  <div class="grid">
{cards}
  </div>
</section>

<section class="wrap">
  <div class="shots">
{shots}
  </div>
</section>

<section class="wrap" id="how">
  <h2>{t['how']}</h2>
  <ol class="steps">
{steps}
  </ol>
  <div class="blocks">
{blocks}
  </div>
</section>

<section class="wrap" id="help">
  <h2>{t['help']}</h2>
  <p class="sub">{t['help_sub']}</p>

{faq}
</section>

<section class="wrap" id="contact">
  <div class="contact">
    <h2>{t['talk_h']}</h2>
    <p>{t['talk_p']}</p>
    <a class="mail" href="mailto:{MAIL}?subject={subject}">{MAIL}</a>
  </div>
</section>
</main>

'''
    return fill(head(t, lang, 'index', t['s_title'], t['s_desc'], og) + body +
                footer(t, lang, 'index', f'<a href="privacy.html">{t["privacy"]}</a>'))


def privacy_page(lang):
    t = T[lang]
    secs = '\n\n'.join(f'  <h2>{h}</h2>\n  <p>{p}</p>' for h, p in t['p_secs'])
    body = f'''<div class="top">
  <a href="./"><img src="../img/logo.png" alt="Match"></a>
  <nav><a href="./#how">{t['how']}</a><a href="./#help">{t['help_short']}</a><a href="./#contact">{t['contact']}</a>{picker(t, lang)}</nav>
</div>
<article class="doc">
  <span class="pill">{t['pill']}</span>
  <h1>{t['p_h1']}</h1>
  <p class="sub">{t['p_date']}</p>

  <p>{t['p_intro']}</p>

{secs}
</article>
'''
    return fill(head(t, lang, 'privacy', t['p_title'], t['p_desc']) + body +
                footer(t, lang, 'privacy', f'<a href="./">{t["support"]}</a>'))


def root_page(page):
    """The root pages only pick a language: the one chosen before, else the browser's, else English."""
    path = '' if page == 'index' else 'privacy.html'
    title = 'Match: Water Sort — Support' if page == 'index' else 'Match: Water Sort — Privacy Policy'
    alts = '\n'.join(f'<link rel="alternate" hreflang="{T[l]["html"]}" href="{SITE}{l}/{path}">' for l in ORDER)
    links = ' '.join(f'<a href="{l}/{path}" hreflang="{T[l]["html"]}" lang="{T[l]["html"]}">{T[l]["name"]}</a>' for l in ORDER)
    langs = ','.join(f"'{l}'" for l in ORDER)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<script>
(function () {{
  var L = [{langs}], pick = 'en';
  try {{ var s = localStorage.getItem('match.lang'); if (L.indexOf(s) >= 0) pick = s; else s = null; }} catch (e) {{ s = null; }}
  if (!s) {{
    var a = navigator.languages || [navigator.language || 'en'];
    for (var i = 0; i < a.length; i++) {{
      var c = String(a[i] || '').toLowerCase().split('-')[0];
      if (L.indexOf(c) >= 0) {{ pick = c; break; }}
    }}
  }}
  location.replace(pick + '/{path}' + location.hash);
}})();
</script>
<noscript><meta http-equiv="refresh" content="0; url=en/{path}"></noscript>
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}{path}">
<meta name="theme-color" content="#0b1150">
<link rel="icon" href="img/favicon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="pickpage">
  <img src="img/logo.png" alt="Match">
  <nav class="langs">{links}</nav>
</div>
</body>
</html>
'''


here = os.path.dirname(os.path.abspath(__file__))
for lang in ORDER:
    os.makedirs(os.path.join(here, lang), exist_ok=True)
    for name, html in (('index.html', index_page(lang)), ('privacy.html', privacy_page(lang))):
        with open(os.path.join(here, lang, name), 'w', encoding='utf-8') as f:
            f.write(html)
for page, name in (('index', 'index.html'), ('privacy', 'privacy.html')):
    with open(os.path.join(here, name), 'w', encoding='utf-8') as f:
        f.write(root_page(page))
print('built', ', '.join(ORDER))
