% Author-year BibTeX style for this manuscript's JF and RFS reference lists.
% \refchoice{JF}{RFS} is selected in the manuscript. JFE uses elsarticle-harv.
ENTRY
 { author title year journal volume pages shortpages doi url
   type number institution howpublished note editor booktitle address publisher }
 {} {}
INTEGERS { i n }
STRINGS { list mode result fmt }
FUNCTION {not} { { #0 } { #1 } if$ }
FUNCTION {and} { 'skip$ { pop$ #0 } if$ }
FUNCTION {variant}
{ 'fmt := "\refchoice{" swap$ * "}{" * fmt * "}" * }
FUNCTION {names}
{ 'mode := 'list := list num.names$ 'n :=
  #1 'i := "" 'result :=
  { i n > not }
  { i #1 >
      { i n =
          { n #2 = mode "cite" = and { " and " } { ", and " } if$ }
          { ", " } if$
        result swap$ * 'result := }
      'skip$ if$
    mode "cite" =
      { "{vv~}{ll}" }
      { i #1 = mode "edit" = not and mode "edabbr" = not and
          { mode "full" = { "{vv~}{ll}{, ff}{, jj}" } { "{vv~}{ll}{, f.}{, jj}" } if$ }
          { mode "abbr" = mode "edabbr" = + { "{f.~}{vv~}{ll}{, jj}" } { "{ff~}{vv~}{ll}{, jj}" } if$ }
        if$ }
    if$ 'fmt :=
    result list i fmt format.name$ * 'result :=
    i #1 + 'i :=
  } while$
  result
}
FUNCTION {start.entry}
{ newline$
  "\bibitem[" write$
  author num.names$ #3 >
    { author #1 "{vv~}{ll}" format.name$ " et~al." * }
    { author "cite" names } if$ write$
  "(" year * ")]{" * cite$ * "}" * write$ newline$
  author "full" names ", " * year * ", " *
  author "abbr" names add.period$ " " * year * ". " *
  variant write$ newline$
  doi empty$
    { url empty$ { "" } { url } if$ }
    { "https://doi.org/" doi * } if$ 'fmt :=
  fmt empty$
    { title }
    { "\href{" fmt * "}{" * title * "}" * } if$ write$
  title #-1 #1 substring$ "?" =
    { " " }
    { ", " ". " variant } if$ write$
}
FUNCTION {finish.entry}
{ note empty$ 'skip$ { ". " write$ note write$ } if$
  "." write$ newline$
}
FUNCTION {article}
{ start.entry
  "\emph{" journal * "} " * volume * write$
  ", " pages * ":" shortpages empty$ { pages } { shortpages } if$ * variant write$
  finish.entry
}
FUNCTION {techreport}
{ start.entry
  type " " * number * ", " * institution * write$
  finish.entry
}
FUNCTION {incollection}
{ start.entry
  "in " editor "edit" names * ", eds.: \emph{" * booktitle *
    "} (" * publisher * ", " * address * "), " * pages *
  "In \emph{" booktitle * "}, ed. " * editor "edabbr" names * ", " *
    pages * ". " * address * ": " * publisher *
  variant write$
  finish.entry
}
FUNCTION {misc}
{ start.entry howpublished write$ finish.entry }
FUNCTION {default.type} { misc }
FUNCTION {presort}
{ author purify$ "l" change.case$ "  " * year * "  " * title purify$ "l" change.case$ *
  #1 entry.max$ substring$ 'sort.key$ := }
FUNCTION {begin.bib}
{ "\begin{thebibliography}{99}" write$ newline$ }
FUNCTION {end.bib}
{ "\end{thebibliography}" write$ newline$ }
READ
ITERATE {presort}
SORT
EXECUTE {begin.bib}
ITERATE {call.type$}
EXECUTE {end.bib}
