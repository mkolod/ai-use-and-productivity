-- Render ```math fenced blocks (the program's source convention, which GitHub displays) as display math in PDFs.
function CodeBlock(el)
  if el.classes:includes('math') then
    return pandoc.Para({pandoc.Math('DisplayMath', el.text)})
  end
end
