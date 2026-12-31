# Decisions

## 31 Dec 2026: the stack becomes a scroll film

Aman asked for scrolling alone to tell the story, with small animations inside each layer, the related projects shown on the objects, and the page around it kept quiet. The camera follows one tap down through the five layers and ends on what one person can run.

- **Live 3D, which reverses yesterday's choice of pictures:** the camera has to go close to any object at any moment, and pictures or video for that would be far larger. The soft light is worked out in Blender beforehand, so a phone only has to draw one mesh for each layer and one sun shadow.
- **three.js, packed into our own file:** still nothing loads from other sites. The cost is 151 kB zipped. The fallback panels cover devices without 3D.
- **Mona Sans in place of Rethink Sans:** one file holds all weights and widths, so the words in the film can open up as they arrive, and the resume uses the same face.
- **Scroll position is the only clock:** going back up plays it backwards, and nothing takes the scroll wheel away from the reader.

## 30 Dec 2026: the layered stack design

Aman picked it from six designs. It shows the widest range fastest and ties each skill to finished work. It replaces the dark "Latent Space" design, which stays in git history.

- **3D picture:** five Blender scenes, one per layer, saved as WebP pictures. Replaced by live 3D on 31 Dec 2026; the pictures stay as the fallback.
- **No animation libraries or web font service:** the old pages loaded three scripts and four fonts from other sites. The new ones load nothing from elsewhere.
- **Resume in one column:** some applicant tracking systems read two-column pages in the wrong order.

## 30 Dec 2026: own products are shown

Products Aman built outside work appear by product name on the site, the resume and the README.
