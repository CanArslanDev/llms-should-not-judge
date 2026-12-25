// Page layout for the PDF. Pandoc fills in the fields between dollar signs.
#set document(title: "$title-plain$", author: "$author-plain$", keywords: ($for(keywords)$"$keywords$"$sep$, $endfor$))
#set page(paper: "a4", margin: (x: 2.6cm, y: 2.6cm), numbering: "1", number-align: center)
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "en")
#set smartquote(enabled: false)
#set par(justify: true, leading: 0.68em, spacing: 1.05em)
#set heading(numbering: "1.1")
#show heading: set text(hyphenate: false)
#show heading.where(level: 1): it => block(above: 1.8em, below: 0.9em, text(size: 14pt, it))
#show heading.where(level: 2): it => block(above: 1.4em, below: 0.7em, text(size: 11.5pt, it))
#show link: set text(fill: rgb("#1b4f8f"))
#show figure: set block(breakable: false)
#show figure.caption: it => align(left, text(size: 9pt, it.body))
#show figure.where(kind: image): set figure(supplement: none, numbering: none)
#show table: set text(size: 8.2pt)
#show table: set par(justify: false)
#show table: set align(left)
#set table(inset: 4.5pt, stroke: (x, y) => if y == 0 { (bottom: 0.7pt) } else { (bottom: 0.2pt + luma(190)) })
#let horizontalrule = line(start: (25%, 0%), end: (75%, 0%))
#show terms: it => it.children.map(child => [#strong[#child.term] #h(0.4em) #child.description]).join(parbreak())

#align(center)[
  #block(below: 1em, text(size: 18pt, weight: "bold", hyphenate: false)[$title$])
  #text(size: 11.5pt)[$author$] \
  #text(size: 9.5pt)[Version $version$, $date$]
]
#v(0.6em)
#block(inset: (x: 1.2cm))[
  #text(size: 9.6pt)[*Abstract.* $abstract$]
  #v(0.2em)
  #text(size: 9.6pt)[*Keywords:* $for(keywords)$$keywords$$sep$, $endfor$]
]
#v(0.8em)

$body$
