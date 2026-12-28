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
  "related": ["programa-ayuda.html"], "more": ["alimentos-inundaciones-piura", "navidad-solidaria-utp", "agua-medio-piura"], "t": 23.3,
 },
 {
  "slug": "navidad-kongacha", "ig": "DhVghgURtrJ", "date": "2026-12-24T10:19:42-05:00", "tag": "Navidad", "group": "navidad",
  "place": "Kongacha, Incahuasi (Lambayeque)", "seo": "Navidad en Kongacha, Lambayeque | Fundación Atenea",
  "short": "Navidad en Kongacha: llevamos juguetes, nos regalaron su alegría",
  "h1": 'Navidad en Kongacha: <span class="ital mag">nos regalaron su alegría.</span>',
  "desc": "Video de la Navidad en Kongacha: juguetes, show infantil y chocolate caliente para niñas y niños de Incahuasi, Lambayeque, con la Fundación Atenea.",
  "lead": "A veces la Navidad empieza con una taza caliente y termina en una fiesta. Así fue nuestro día con las niñas y los niños de Kongacha.",
  "alt": "Niña sonriente con poncho de colores durante la fiesta de Navidad en Kongacha",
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
  "related": ["programa-ayuda.html", "programa-salud.html"], "more": ["canastas-las-lomas", "navidad-solidaria-utp", "agua-medio-piura"], "t": 10.8,
 },
 {
  "slug": "chocolatada-kongacha", "ig": "DhBmZqFRalQ", "date": "2026-12-16T16:46:22-05:00", "tag": "Chocolatada", "group": "navidad",
  "place": "Kongacha, Incahuasi (Lambayeque)", "seo": "Chocolatada solidaria en Kongacha, Lambayeque | Atenea",
  "short": "Chocolatada solidaria en Kongacha: una olla, mucha leña y mucho amor",
  "h1": 'Chocolatada solidaria en Kongacha: <span class="ital mag">una olla y mucho amor.</span>',
  "desc": "Video de la chocolatada solidaria en Kongacha, Lambayeque: la comunidad y los voluntarios de la Fundación Atenea preparan chocolate caliente a leña para compartir.",
  "lead": "Subimos hasta Kongacha con ayuda, chocolate y regalos. La comunidad puso la leña, las manos y la sonrisa.",
  "alt": "Voluntaria de la Fundación Atenea reparte chocolate y regalos a niñas y niños en Kongacha",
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
  "related": ["programa-ninez.html"], "more": ["navidad-solidaria-utp", "show-navideno-ninos", "canastas-las-lomas"], "t": 23.8,
 },
 {
  "slug": "rumbo-a-kongacha", "ig": "Dg6A_DZi81B", "date": "2026-12-13T18:04:23-05:00", "tag": "En camino", "group": "navidad",
  "place": "Camino a Kongacha, Incahuasi (Lambayeque)", "seo": "Rumbo a Kongacha, Lambayeque: cruzando ríos | Atenea",
  "short": "Rumbo a Kongacha: ríos crecidos, barro y una promesa",
  "h1": 'Rumbo a Kongacha: <span class="ital mag">ríos crecidos y una promesa.</span>',
  "desc": "Video del viaje a Kongacha: la Fundación Atenea cruza ríos crecidos, barro y neblina para llevar ayuda a niñas y niños de Incahuasi, Lambayeque.",
  "lead": "La lluvia se llevó casi todo en Piura, pero teníamos una promesa. Cruzamos ríos crecidos, barro, neblina y noche cerrada para cumplirla.",
  "alt": "Camioneta de la Fundación Atenea cruza un río crecido rumbo a Kongacha",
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
  "related": ["programa-ninez.html", "programa-ayuda.html"], "more": ["rumbo-a-kongacha", "alimentos-inundaciones-piura", "navidad-solidaria-utp"], "t": 60.6,
 },
]
for _v in VIDEOS:
    _v["file"] = "video-" + _v["slug"] + ".html"
BY_SLUG = {v["slug"]: v for v in VIDEOS}
VIDEO_FILES = {v["file"] for v in VIDEOS}
