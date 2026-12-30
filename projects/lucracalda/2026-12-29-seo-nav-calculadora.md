# Dec 29, 2026: SEO surfaces, nav and auth spacing (mm77, #264)
- Header nav: tool link "Calculadora" first in desktop center nav; mobile header stays wordmark + Entrar (3 items collide at 360). Mobile discovery via a quiet hero text link, never a second button.
- Current-page nav state: full-opacity text + 2px underline, offset 6px. Nothing more.
- SEO content under a tool reuses the article type system (#193): H2/body scale, Cream formula blocks, guide cards. Everything visible in HTML, no accordions. Tool stays first on mobile.
- Auth shell (#264): overlapping card over the colored band keeps a 16px gap below the chips and a 24px overlap, done with band padding + negative margin (no absolute offsets) so wrapping chips push the card down. Applies to the whole mobile shell (<1024), login and signup alike.
