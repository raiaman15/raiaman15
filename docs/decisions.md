# Decisions

## 31 Dec 2026: every object is pinned with a card, details and links

Aman found the objects too generic and spread out, the scroll too long, and the lines without anything to follow up.

- **One flick, one stop:** the film no longer has a scroll length. It rests on each object until the reader goes on. This takes the wheel over while the film is in view, which the first scroll film avoided. In return nothing is passed by accident, and a long film takes 33 flicks at most, with jumps by layer.
- **A card for each part and product:** the line, where he did it, more details, and links such as GitHub, LinkedIn, a paper or the live product.
- **A link or a demo:** a product with a `url` in the data links to its page, every other one offers a demo by email.
- **Real materials instead of flat colours:** wood, stone, cloth, brass and glass, drawn by our own script, and real text on every screen and label. The plates are fuller and the camera stands closer.
- **He looks like a professional:** a blazer, a fine knit, short hair with a fade, and hands.
- **In software since 2015:** he began as a freelancer, before his first full-time job in February 2017.

## 31 Dec 2026: the stack shows a builder

Aman wants a hiring company to see one person who delivers AI products from idea to live. The five layers of a software diagram said "I know the parts". The new story is "one idea becomes a finished product".

- **From the ground up:** foundations, workshop, intelligence, data and tools, interface, live, and the finished products on top. Every part names the real work it comes from, so proof comes with each skill.
- **Products are switches:** the site is designed as if all current products are finished. Each one has `show` in `data/projects.json`, and one that is not finished when the site goes live stays off.
- **Even scroll:** the camera used to stop at every object and jump to the next. It now follows one curve that slows down but does not stop.
- **One file for each plate** in `art/plates/` and `film/src/acts/`, so a layer can be changed alone.

## 31 Dec 2026: the stack becomes a scroll film

Aman asked for scrolling alone to tell the story, with small animations inside each layer, the related projects shown on the objects, and the page around it kept quiet. The camera follows one tap down through the five layers and ends on what one person can run.

- **Live 3D, which reverses yesterday's choice of pictures:** the camera has to go close to any object at any moment, and pictures or video for that would be far larger. The soft light is worked out in Blender beforehand, so a phone only has to draw one mesh for each layer and one sun shadow.
- **three.js, packed into our own file:** still nothing loads from other sites. The cost is 151 kB zipped. The fallback panels cover devices without 3D.
- **Mona Sans in place of Rethink Sans:** one file holds all weights and widths, so the words in the film can open up as they arrive, and the resume uses the same face.
- **Scroll position is the only clock:** going back up plays it backwards, and nothing takes the scroll wheel away from the reader. Replaced by stops on 31 Dec 2026.

## 30 Dec 2026: the layered stack design

Aman picked it from six designs. It shows the widest range fastest and ties each skill to finished work. It replaces the dark "Latent Space" design, which stays in git history.

- **3D picture:** five Blender scenes, one per layer, saved as WebP pictures. Replaced by live 3D on 31 Dec 2026; the pictures stay as the fallback.
- **No animation libraries or web font service:** the old pages loaded three scripts and four fonts from other sites. The new ones load nothing from elsewhere.
- **Resume in one column:** some applicant tracking systems read two-column pages in the wrong order.

## 30 Dec 2026: own products are shown

Products Aman built outside work appear by product name on the site, the resume and the README.
