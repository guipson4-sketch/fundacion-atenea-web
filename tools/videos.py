"""Videos de la Fundación Atenea ya publicados en Instagram (@fundacionateneapiura).

Cada video genera su propia página (video-*.html) con un H1, sus H2 y H3, VideoObject y entrada en el sitemap de video.
Solo se escribe lo que se ve en el video o lo que ya se publicó: sin cifras ni testimonios inventados.
Para sumar uno nuevo: copia un bloque, deja el MP4 en assets/video/ y las portadas en assets/img/videos/.
"""

IG = "https://www.instagram.com/reel/"

# Orden: del más reciente al más antiguo.
VIDEOS = [
 {
  "slug": "alimentos-inundaciones-piura", "ig": "DhgI-gCBcI6", "date": "2026-12-28T13:25:36-05:00", "tag": "Inundaciones", "group": "emergencia",
  "place": "Piura", "seo": "Ayuda por inundaciones en Piura: alimentos | Atenea",
  "short": "Alimentos y bebidas para familias afectadas por las inundaciones en Piura",
  "h1": 'Alimentos para familias afectadas por las <span class="ital mag">inundaciones en Piura.</span>',
  "desc": "Video: voluntarios de la Fundación Atenea reparten alimentos y bebidas a familias afectadas por las inundaciones en Piura. Mira cómo ayudar.",
  "lead": "El agua entró a las calles y a las casas. Nuestro equipo salió con alimentos preparados y bebidas para acompañar a las familias afectadas.",
  "alt": "Voluntaria de la Fundación Atenea entrega una bebida a una vecina afectada por las inundaciones en Piura",
  "secs": [("Así fue la entrega de alimentos en Piura", [
     ("Calles bajo el agua", "El video empieza donde empezó la emergencia: calles inundadas y casas rodeadas de agua en Piura."),
     ("Del vehículo a las manos de cada familia", "Los voluntarios descargan las bebidas, arman las bolsas y las reparten una por una. Algunas entregas se hacen en la puerta de la casa; otras, en un punto donde se reúnen los vecinos."),
     ("La voz de una vecina", "Al final habla una de las personas que vive la emergencia. La escuchamos porque ayudar también es eso: quedarse a oír."),
   ]), ("Qué necesita una familia después de una inundación", [
     ("Comida lista y agua segura", "Cuando la cocina se moja y no hay dónde guardar víveres, un plato listo y una bebida cerrada resuelven el día."),
     ("Compañía en los días que siguen", "Limpiar, secar y volver a empezar toma tiempo. Por eso la ayuda no termina con la primera entrega."),
   ])],
  "related": ["programa-ayuda.html"], "more": ["inundaciones-catacaos", "agua-medio-piura", "lo-que-el-agua-no-se-lleva"], "t": 43.3,
 },
 {
  "slug": "navidad-solidaria-utp", "ig": "DheD_B5RtDt", "date": "2026-12-27T18:03:08-05:00", "tag": "Navidad", "group": "navidad",
  "place": "Piura", "seo": "Navidad solidaria en Piura con la UTP | Fundación Atenea",
  "short": "Navidad solidaria en Piura: show infantil y juguetes con el apoyo de la UTP",
  "h1": 'Navidad solidaria en Piura, <span class="ital mag">con el apoyo de la UTP.</span>',
  "desc": "Video de la Navidad solidaria en Piura: show infantil, Papá Noel y juguetes para niñas y niños, con el apoyo de la Universidad Tecnológica del Perú (UTP).",
  "lead": "Show infantil, Papá Noel, juguetes y muchas niñas y niños bailando. Una jornada que fue posible gracias a un aliado que creyó en esta causa.",
  "alt": "Una animadora y un reno saludan junto a niñas y niños en la Navidad solidaria de la Fundación Atenea en Piura",
  "secs": [("Cómo fue la Navidad solidaria en Piura", [
     ("Show infantil con Papá Noel", "Animadoras, un reno y Papá Noel hacen bailar a las niñas y los niños, que siguen el show en ronda bajo el techo de la losa."),
     ("Entrega de juguetes", "Después del show llega la entrega. Cada juguete lleva detrás el cariño de muchas personas que donaron, empacaron y cargaron."),
     ("Una voz de la jornada", "En la última parte del video, una de las personas que estuvo ese día habla a la cámara."),
   ]), ("Gracias, Universidad Tecnológica del Perú", [
     ("Una alianza que multiplica la ayuda", "Con el apoyo de la UTP logramos llegar a más personas. Cuando una institución se suma, la ayuda alcanza para más familias."),
     ("¿Tu empresa o universidad quiere sumarse?", 'Trabajamos con instituciones que quieran llevar ayuda a las comunidades de Piura. <a href="involucrate.html#alianzas">Conoce cómo ser aliado</a>.'),
   ])],
  "related": ["programa-ninez.html"], "more": ["inundaciones-catacaos", "show-navideno-ninos", "navidad-tambo-grande"], "t": 11.9,
 },
 {
  "slug": "inundaciones-catacaos", "ig": "DhVvUsdBPFW", "date": "2026-12-24T12:29:00-05:00", "tag": "Inundaciones", "group": "emergencia",
  "place": "Catacaos, Piura", "seo": "Inundaciones en Catacaos: ayuda a familias | Atenea",
  "short": "Inundaciones en Catacaos: ayuda de puerta en puerta",
  "h1": 'Inundaciones en Catacaos: ayuda <span class="ital mag">de puerta en puerta.</span>',
  "desc": "Video de la ayuda en Catacaos, Piura: con el agua hasta las rodillas, la Fundación Atenea llevó baldes con ayuda a familias inundadas, junto a la UTP.",
  "lead": "Caminamos con el agua hasta las rodillas, de puerta en puerta, para llevar un poquito de esperanza a las familias de Catacaos.",
  "alt": "Voluntaria de la Fundación Atenea lleva un balde con ayuda en Catacaos",
  "secs": [("La emergencia en Catacaos, vista de cerca", [
     ("Casas con el agua adentro", "Patios convertidos en lagunas, ropa y zapatos flotando, familias paradas en el único rincón seco. Eso encontró el equipo al llegar a Catacaos."),
     ("Baldes con ayuda para cada hogar", "La ayuda va en baldes con tapa: protege lo que llevan dentro y, después, el balde sigue sirviendo en casa."),
     ("Una vecina habla por su comunidad", "El video cierra con una vecina que toma la palabra, rodeada de su comunidad."),
   ]), ("No llegamos solos a Catacaos", [
     ("El apoyo de la UTP", "Gracias a la Universidad Tecnológica del Perú logramos llegar a más personas en esta jornada."),
     ("Cómo pedir ayuda", 'Si tu familia fue afectada por las lluvias, <a href="contacto.html">escríbenos</a> y cuéntanos dónde estás. La orientación es gratuita.'),
   ])],
  "related": ["programa-ayuda.html"], "more": ["alimentos-inundaciones-piura", "navidad-solidaria-utp", "agua-medio-piura"], "t": 23.3,
 },
 {
  "slug": "navidad-kongacha", "ig": "DhVghgURtrJ", "date": "2026-12-24T10:19:42-05:00", "tag": "Navidad", "group": "navidad",
  "place": "Kongacha, sierra norte del Perú", "seo": "Navidad en Kongacha: juguetes y alegría | Atenea",
  "short": "Navidad en Kongacha: llevamos juguetes, nos regalaron su alegría",
  "h1": 'Navidad en Kongacha: <span class="ital mag">nos regalaron su alegría.</span>',
  "desc": "Video de la Navidad en Kongacha: juguetes, show infantil y chocolate caliente para niñas y niños de la sierra norte del Perú, con la Fundación Atenea.",
  "lead": "A veces la Navidad empieza con una taza caliente y termina en una fiesta. Así fue nuestro día con las niñas y los niños de Kongacha.",
  "alt": "Niña sonriente con poncho de colores durante la fiesta de Navidad en Kongacha",
  "secs": [("Un día de fiesta en Kongacha", [
     ("Primero, una taza caliente", "En la sierra hace frío. Por eso la jornada comienza sirviendo chocolate a cada niña, niño y adulto que espera sentado sobre el pasto."),
     ("Después, baile y personajes", "Las animadoras, Papá Noel y un reno convierten la explanada en una fiesta, con la comunidad entera alrededor."),
     ("Y al final, los juguetes", "Los regalos pasan de mano en mano y aparecen las sonrisas que dan sentido al viaje."),
   ]), ("Lo que nos llevamos de Kongacha", [
     ("Una comunidad que recibe como en casa", "Ponchos tejidos, sombreros y mucho cariño: las familias de Kongacha nos abrieron su comunidad y participaron en todo."),
     ("La historia completa del viaje", 'Antes de esta fiesta hubo ríos crecidos y barro. Mira <a href="video-rumbo-a-kongacha.html">el camino a Kongacha</a> y <a href="video-chocolatada-kongacha.html">cómo se preparó la chocolatada</a>.'),
   ])],
  "related": ["programa-ninez.html"], "more": ["rumbo-a-kongacha", "chocolatada-kongacha", "navidad-tambo-grande"], "t": 39.6,
 },
 {
  "slug": "show-navideno-ninos", "ig": "DhImi4Lq0p7", "date": "2026-12-19T10:01:52-05:00", "tag": "Navidad", "group": "navidad",
  "place": "Piura", "seo": "Show navideño para niños en Piura | Fundación Atenea",
  "short": "Show navideño y bebidas para niñas, niños y familias",
  "h1": 'Show navideño para niñas y niños: <span class="ital mag">una mañana de sorpresas.</span>',
  "desc": "Video del show navideño para niñas, niños y familias: agua, bebidas, villancicos y juegos con los voluntarios de la Fundación Atenea de Piura.",
  "lead": "Llevamos agua, bebidas y un show navideño. Entre risas, villancicos y abrazos, recordamos que la solidaridad se vive en comunidad.",
  "alt": "Voluntarios de la Fundación Atenea posan con decenas de niñas, niños y familias después del show navideño",
  "secs": [("Una mañana de Navidad en comunidad", [
     ("La llegada a Nuevo Chancay", "El letrero de bienvenida de Nuevo Chancay abre el video. Desde ahí, los voluntarios cargan paquetes de agua y bebidas hasta el punto de encuentro."),
     ("Música, juegos y un show para la niñez", "Sentados sobre el grass, decenas de niñas y niños siguen a las animadoras, cantan y salen a jugar."),
     ("La foto de todos juntos", "Familias, niñas, niños y voluntarios se despiden en una sola foto."),
   ]), ("Por qué celebramos la Navidad en las comunidades", [
     ("Cada niño, una sonrisa", "Un show y un regalo no resuelven todo, pero le dicen a una niña o a un niño que alguien pensó en ellos."),
     ("Lleva una jornada a tu comunidad", '¿Conoces un lugar que necesite una actividad así? <a href="contacto.html">Escríbenos</a> y conversemos.'),
   ])],
  "related": ["programa-ninez.html"], "more": ["navidad-tambo-grande", "navidad-solidaria-utp", "agua-medio-piura"], "t": 38.6,
 },
 {
  "slug": "canastas-navidenas-piura", "ig": "DhBqhsMB_HU", "date": "2026-12-16T17:21:55-05:00", "tag": "Canastas", "group": "navidad",
  "place": "Piura", "seo": "Canastas navideñas en Piura: entrega a familias | Atenea",
  "short": "Canastas navideñas y pañales para familias de Piura",
  "h1": 'Canastas navideñas en Piura, <span class="ital mag">casa por casa.</span>',
  "desc": "Video de la entrega de canastas navideñas y pañales a familias de Piura. Voluntarios de la Fundación Atenea visitan, escuchan y acompañan.",
  "lead": "Llevamos cajas navideñas y pañales a familias que nos abrieron las puertas de su hogar. Escuchamos, compartimos y acompañamos.",
  "alt": "Voluntaria de la Fundación Atenea lleva paquetes de pañales para familias de Piura",
  "secs": [("Cómo se entregaron las canastas navideñas", [
     ("Cajas y pañales sobre el hombro", "El equipo baja la carga y la lleva caminando hasta donde esperan las familias."),
     ("Sentarse a conversar", "La visita no es solo dejar una caja. Los voluntarios se sientan, preguntan y escuchan a cada familia, también a quienes se movilizan en silla de ruedas."),
     ("El testimonio de una vecina", "Junto a su árbol de Navidad, una mujer comparte unas palabras con el equipo."),
   ]), ("Donar una canasta navideña en Piura", [
     ("Qué puede llevar una canasta", "Alimentos que duran, como arroz, menestras, aceite o leche, y artículos de cuidado, como los pañales. Si quieres donar, pregúntanos primero qué hace falta."),
     ("Cómo coordinar tu aporte", 'Escríbenos por WhatsApp o lee nuestra <a href="guia-como-donar-en-piura.html">guía para donar en Piura</a>.'),
   ])],
  "related": ["programa-ayuda.html", "programa-salud.html"], "more": ["canastas-las-lomas", "navidad-solidaria-utp", "agua-medio-piura"], "t": 10.8,
 },
 {
  "slug": "chocolatada-kongacha", "ig": "DhBmZqFRalQ", "date": "2026-12-16T16:46:22-05:00", "tag": "Chocolatada", "group": "navidad",
  "place": "Kongacha, sierra norte del Perú", "seo": "Chocolatada solidaria en Kongacha | Fundación Atenea",
  "short": "Chocolatada solidaria en Kongacha: una olla, mucha leña y mucho amor",
  "h1": 'Chocolatada solidaria en Kongacha: <span class="ital mag">una olla y mucho amor.</span>',
  "desc": "Video de la chocolatada solidaria en Kongacha: la comunidad y los voluntarios de la Fundación Atenea preparan chocolate caliente a leña para compartir.",
  "lead": "Subimos hasta Kongacha con ayuda, chocolate y regalos. La comunidad puso la leña, las manos y la sonrisa.",
  "alt": "Voluntaria de la Fundación Atenea reparte chocolate y regalos a niñas y niños en Kongacha",
  "secs": [("Cómo se hace una chocolatada en la sierra", [
     ("La comunidad carga con nosotros", "Apenas llega el vehículo, las niñas, los niños y sus familias ayudan a bajar las cajas."),
     ("Chocolate a leña", "En la cocina, entre humo y vapor, las mujeres de Kongacha mueven la olla con sus trajes de colores. Todos quisieron ayudar, con entusiasmo."),
     ("Una taza para cada quien", "El chocolate se reparte al aire libre, taza por taza, junto con los regalos."),
   ]), ("Organiza o apoya una chocolatada solidaria", [
     ("Qué hace falta", "Chocolate, leche, azúcar, tazas, ollas grandes, transporte y voluntarios. Lo más valioso es coordinar antes con la comunidad."),
     ("Súmate a la próxima", 'Puedes <a href="voluntariado.html">postular como voluntaria o voluntario</a> o apoyar con insumos.'),
   ])],
  "related": ["programa-ninez.html", "programa-ayuda.html"], "more": ["navidad-kongacha", "rumbo-a-kongacha", "show-navideno-ninos"], "t": 38.3,
 },
 {
  "slug": "agua-medio-piura", "ig": "Dg-bzCzhASW", "date": "2026-12-15T11:16:34-05:00", "tag": "Agua", "group": "emergencia",
  "place": "Medio Piura", "seo": "Agua para familias del Medio Piura | Fundación Atenea",
  "short": "Agua para cerca de 500 familias del Medio Piura",
  "h1": 'Agua para cerca de 500 familias <span class="ital mag">del Medio Piura.</span>',
  "desc": "Video del abastecimiento de agua a cerca de 500 familias del Medio Piura con camión cisterna. Cada balde llenado es un alivio. Fundación Atenea.",
  "lead": "Cuando el agua falta, la comunidad se une. Llevamos una cisterna y los vecinos salieron con baldes, tinas y cilindros.",
  "alt": "Voluntario de la Fundación Atenea lleva dos baldes de agua a familias del Medio Piura",
  "secs": [("Cómo fue el reparto de agua en el Medio Piura", [
     ("La cisterna llega al barrio", "Un camión con agua para consumo humano se detiene frente a las casas y empieza el movimiento."),
     ("Baldes, tinas y cilindros en fila", "La manguera va pasando de un recipiente a otro. Los vecinos se ayudan entre ellos para acomodar y cargar."),
     ("Lo que dice un vecino", "Con la cisterna detrás, uno de los participantes habla sobre la jornada."),
   ]), ("Por qué el agua es lo primero en una emergencia", [
     ("Beber, cocinar y asearse", "Sin agua segura todo lo demás se complica: la comida, la higiene y la salud de las niñas y los niños."),
     ("Cómo guardar el agua en casa", "Usa recipientes limpios y con tapa, y saca el agua con una jarra limpia, no con las manos."),
   ])],
  "related": ["programa-ayuda.html", "programa-salud.html"], "more": ["inundaciones-catacaos", "alimentos-inundaciones-piura", "canastas-navidenas-piura"], "t": 11.9,
 },
 {
  "slug": "canastas-las-lomas", "ig": "Dg6RuCjBd1K", "date": "2026-12-13T20:30:25-05:00", "tag": "Canastas", "group": "navidad",
  "place": "Las Lomas, Piura", "seo": "Canastas navideñas en Las Lomas, Piura | Atenea",
  "short": "Canastas navideñas para familias de Las Lomas",
  "h1": 'Canastas navideñas en Las Lomas: <span class="ital mag">no están solos.</span>',
  "desc": "Video de la entrega de canastas navideñas en Las Lomas, Piura: la Fundación Atenea visita a las familias con un mensaje sencillo, no están solos.",
  "lead": "Llegamos a Las Lomas con un mensaje sencillo: no están solos. Cada canasta es un gesto de cariño para las familias que nos recibieron.",
  "alt": "Voluntaria de la Fundación Atenea entrega una canasta navideña a una vecina de Las Lomas, Piura",
  "secs": [("La entrega de canastas en Las Lomas", [
     ("El camino hasta Las Lomas", "El video empieza entre el verde y el cielo cargado de nubes del camino a Las Lomas, en plena temporada de lluvias."),
     ("Una canasta, un saludo", "Las vecinas pasan una por una. Cada entrega es una mirada, una sonrisa y unas palabras."),
     ("La comunidad reunida", "Al final, familias y voluntarios posan juntos en el local donde nos recibieron."),
   ]), ("Ayuda para familias de Las Lomas y la región Piura", [
     ("A quién acompañamos", "A familias en situación de vulnerabilidad, en la ciudad y en los distritos. Toda la orientación es gratuita."),
     ("Avísanos si conoces un caso", 'Si una familia cercana necesita apoyo, <a href="contacto.html">cuéntanos su situación</a>.'),
   ])],
  "related": ["programa-ayuda.html"], "more": ["canastas-navidenas-piura", "navidad-tambo-grande", "agua-medio-piura"], "t": 12.4,
 },
 {
  "slug": "navidad-tambo-grande", "ig": "Dg6RjwKSWON", "date": "2026-12-13T20:29:08-05:00", "tag": "Navidad", "group": "navidad",
  "place": "Tambo Grande, Piura", "seo": "Navidad en Tambo Grande: juegos y regalos | Atenea",
  "short": "Navidad en Tambo Grande: risas, juegos, música y regalos",
  "h1": 'Navidad en Tambo Grande: <span class="ital mag">cada sonrisa vale cada kilómetro.</span>',
  "desc": "Video de la Navidad en Tambo Grande, Piura: Papá Noel, juegos, música y regalos para niñas y niños, con voluntarios de la Fundación Atenea.",
  "lead": "Risas, juegos, música y regalos. Las niñas, los niños y sus familias nos recibieron con una alegría que nos llenó el corazón.",
  "alt": "Papá Noel saluda junto a un niño durante la Navidad de la Fundación Atenea en Tambo Grande, Piura",
  "secs": [("La fiesta de Navidad en Tambo Grande", [
     ("Un local lleno de color", "Globos rojos, animadoras y personajes reciben a las niñas y los niños que ya esperan sentados."),
     ("Juegos con mamás y papás", "No solo juegan los más pequeños: las familias también salen al frente y se ríen con ellos."),
     ("Regalos y foto con Papá Noel", "Las niñas y los niños se acercan, saludan y reciben su regalo de manos del equipo."),
   ]), ("Palabras desde Tambo Grande", [
     ("Una vecina con el micrófono", "Con un niño en brazos, una mujer habla frente a la comunidad. Su intervención ocupa la última parte del video."),
     ("Gracias a quienes lo hicieron posible", "Detrás de cada regalo hay personas que donaron, empacaron y viajaron."),
   ])],
  "related": ["programa-ninez.html"], "more": ["navidad-solidaria-utp", "show-navideno-ninos", "canastas-las-lomas"], "t": 23.8,
 },
 {
  "slug": "rumbo-a-kongacha", "ig": "Dg6A_DZi81B", "date": "2026-12-13T18:04:23-05:00", "tag": "En camino", "group": "navidad",
  "place": "Camino a Kongacha, sierra norte del Perú", "seo": "Rumbo a Kongacha: ayuda que cruza ríos | Atenea",
  "short": "Rumbo a Kongacha: ríos crecidos, barro y una promesa",
  "h1": 'Rumbo a Kongacha: <span class="ital mag">ríos crecidos y una promesa.</span>',
  "desc": "Video del viaje a Kongacha: la Fundación Atenea cruza ríos crecidos, barro y neblina para llevar ayuda a niñas y niños de la sierra norte del Perú.",
  "lead": "La lluvia se llevó casi todo en Piura, pero teníamos una promesa. Cruzamos ríos crecidos, barro, neblina y noche cerrada para cumplirla.",
  "alt": "Camioneta de la Fundación Atenea cruza un río crecido rumbo a Kongacha",
  "secs": [("El viaje a Kongacha, paso a paso", [
     ("Alistar la carga", "Las manos del equipo aseguran las cajas antes de salir. Son varios vehículos y un camino largo por delante."),
     ("Cruzar el río", "Las camionetas entran al agua una detrás de otra. Al otro lado había niñas y niños esperando."),
     ("Trocha, neblina y noche", "El camino sube entre árboles y barro hasta que oscurece. En medio de la noche aparece el letrero de Kongacha."),
   ]), ("Por qué valía la pena llegar", [
     ("Lo perdimos casi todo, no la palabra", "A fines de noviembre, la lluvia inundó el lugar donde guardábamos los juguetes. El viaje se hizo igual."),
     ("Lo que pasó al llegar", 'Hubo <a href="video-chocolatada-kongacha.html">chocolatada a leña</a> y una <a href="video-navidad-kongacha.html">fiesta de Navidad con la comunidad</a>.'),
   ])],
  "related": ["programa-ayuda.html", "programa-ninez.html"], "more": ["chocolatada-kongacha", "navidad-kongacha", "lo-que-el-agua-no-se-lleva"], "t": 34.5,
 },
 {
  "slug": "lo-que-el-agua-no-se-lleva", "ig": "DgaV7PIil6D", "date": "2026-12-01T10:51:58-05:00", "tag": "Lluvias", "group": "emergencia",
  "place": "Piura", "seo": "Donar juguetes en Piura tras las lluvias | Atenea",
  "short": "Lo que el agua no se lleva: la lluvia, los juguetes y la promesa",
  "h1": 'Lo que el agua <span class="ital mag">no se lleva.</span>',
  "desc": "Video: la lluvia en Piura inundó el lugar donde la Fundación Atenea guardaba los juguetes de Navidad. Así volvimos a empezar y así puedes donar.",
  "lead": "El 26 de noviembre la lluvia se llevó casi todos nuestros juguetes de Navidad. Las manos, las promesas y las ganas siguen intactas.",
  "alt": "Voluntarios de la Fundación Atenea cargan cajas para preparar la Navidad después de las lluvias en Piura",
  "secs": [("La noche en que la lluvia se llevó los juguetes", [
     ("Aquella noche llovió como nunca", "El agua entró sin pedir permiso al lugar donde guardábamos, con tanto cariño, los regalos de la campaña de Navidad."),
     ("Lo que quedó en el barro", "El video muestra las cajas, las muñecas y los juguetes arruinados. Cada uno tenía ya una niña o un niño esperándolo."),
     ("Al día siguiente, manos a la obra", "Los voluntarios volvieron a cargar, a ordenar y a preparar regalos para que nadie se quede sin el suyo."),
   ]), ("Cómo donar juguetes en Piura", [
     ("Juguetes nuevos y en buen estado", "Los juguetes nuevos son los que mejor se reparten. Si tu empresa o colegio quiere organizar una colecta, te ayudamos a coordinarla."),
     ("Escríbenos antes de llevarlos", 'Coordina por WhatsApp o revisa la <a href="guia-como-donar-en-piura.html">guía para donar en Piura</a>.'),
   ])],
  "related": ["programa-ninez.html", "programa-ayuda.html"], "more": ["rumbo-a-kongacha", "alimentos-inundaciones-piura", "navidad-solidaria-utp"], "t": 60.6,
 },
]
for _v in VIDEOS:
    _v["file"] = "video-" + _v["slug"] + ".html"
BY_SLUG = {v["slug"]: v for v in VIDEOS}
VIDEO_FILES = {v["file"] for v in VIDEOS}
