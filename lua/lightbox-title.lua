-- Clean titles for the click-to-enlarge (lightbox) view of figures.
--
-- Quarto builds the lightbox title from the raw caption, so a caption with a
-- citation or math shows "[@key]" and LaTeX there. When an image carries its own
-- short title, as in  ![Caption [@key].](file.png "Short title"){#fig-x},
-- this filter shows that title instead and keeps the "Figure 1.2:" prefix.
-- It must run after Quarto's own filters (see `at: post-render` in _quarto.yml).

function Link(el)
  if not el.classes:includes("lightbox") then
    return nil
  end
  local img = el.content[1]
  if not img or img.t ~= "Image" or img.title == "" or img.title == "fig:" then
    return nil
  end
  local prefix = el.title:match("^(Figure[^:]*: )") or ""
  el.title = prefix .. img.title
  return el
end
