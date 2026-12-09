-- This paper in the companion paper's SSRN layout (used with ssrn_template.tex). No text changes, only typesetting:
--  * ```math blocks become display math (as math_blocks.lua);
--  * <sub>/<sup> HTML tags (dropped by the LaTeX writer) become real subscripts/superscripts;
--  * a bold or italic caption paragraph + pipe table (+ a following "Notes." paragraph) become one
--    booktabs table float, sized to the text width (tabularx for text-heavy columns, natural width otherwise);
--  * the References section gets the natbib/plainnat look (small, tight, hanging indent).

local function latex_inlines(inl)
  return (pandoc.write(pandoc.Pandoc({pandoc.Plain(inl)}), 'latex'):gsub('%s+$', ''))
end

local function latex_blocks(bl)
  return (pandoc.write(pandoc.Pandoc(bl), 'latex'):gsub('%s+$', ''))
end

local function ulen(s) return utf8.len(s) or #s end

local function wrap_tags(inlines, tag, ctor)
  local out, i = pandoc.List(), 1
  while i <= #inlines do
    local el = inlines[i]
    if el.t == 'RawInline' and el.format == 'html' and el.text == '<' .. tag .. '>' then
      local j = i + 1
      while j <= #inlines and not (inlines[j].t == 'RawInline' and inlines[j].text == '</' .. tag .. '>') do j = j + 1 end
      if j <= #inlines then
        local inner = pandoc.List()
        for k = i + 1, j - 1 do inner:insert(inlines[k]) end
        out:insert(ctor(inner))
        i = j + 1
      else
        out:insert(el); i = i + 1
      end
    else
      out:insert(el); i = i + 1
    end
  end
  return out
end

local pass1 = {
  CodeBlock = function(el)
    if el.classes:includes('math') then
      return pandoc.Para({pandoc.Math('DisplayMath', el.text)})
    end
  end,
  Inlines = function(inl)
    return wrap_tags(wrap_tags(inl, 'sub', pandoc.Subscript), 'sup', pandoc.Superscript)
  end,
  -- X + combining macron (M-bar): Latin Modern cannot place U+0304, so set the same symbol as math
  Str = function(el)
    if not el.text:find('\u{0304}') then return nil end
    local out, rest = pandoc.List(), el.text
    while true do
      local a, b = rest:find('[%a]\u{0304}')
      if not a then break end
      if a > 1 then out:insert(pandoc.Str(rest:sub(1, a - 1))) end
      out:insert(pandoc.Math('InlineMath', '\\bar{' .. rest:sub(a, a) .. '}'))
      rest = rest:sub(b + 1)
    end
    if #rest > 0 then out:insert(pandoc.Str(rest)) end
    return out
  end,
}

local function is_caption(b)
  return b and b.t == 'Para' and #b.content == 1 and (b.content[1].t == 'Strong' or b.content[1].t == 'Emph')
end

local function is_notes(b)
  return b and b.t == 'Para' and b.content[1] and b.content[1].t == 'Emph'
    and pandoc.utils.stringify(b.content[1]):match('^Notes') ~= nil
end

local function caption_latex(b)
  local s = b.content[1]
  local c = s.content
  if s.t == 'Strong' and #c >= 5 and c[1].t == 'Str' and c[1].text == 'Table' and c[3].t == 'Str'
      and c[3].text:match('%.$') then
    local rest = pandoc.List()
    for k = 5, #c do rest:insert(c[k]) end
    return '\\textbf{Table ' .. c[3].text .. '} ' .. latex_inlines(rest)
  end
  return latex_inlines({s})
end

local function rows_of(tbl)
  local head, body = {}, {}
  for _, r in ipairs(tbl.head.rows) do head[#head + 1] = r end
  for _, b in ipairs(tbl.bodies) do
    for _, r in ipairs(b.head or {}) do body[#body + 1] = r end
    for _, r in ipairs(b.body) do body[#body + 1] = r end
  end
  return head, body
end

local function table_latex(tbl)
  local ncol = #tbl.colspecs
  local head, body = rows_of(tbl)
  local bw, hw = {}, {}
  for j = 1, ncol do bw[j], hw[j] = 0, 0 end
  for _, r in ipairs(body) do
    for j, cell in ipairs(r.cells) do bw[j] = math.max(bw[j], ulen(pandoc.utils.stringify(cell.contents))) end
  end
  for _, r in ipairs(head) do
    for j, cell in ipairs(r.cells) do hw[j] = math.max(hw[j], ulen(pandoc.utils.stringify(cell.contents))) end
  end
  local total = 0
  for j = 1, ncol do total = total + math.max(bw[j], math.min(hw[j], 10)) + 2 end
  local textcols = {}
  local use_x = false
  if total > 92 then
    for j = 1, ncol do
      if bw[j] > 23 then textcols[j] = true; use_x = true end
    end
  end
  local spec = {}
  for j, cs in ipairs(tbl.colspecs) do
    local a = cs[1]
    local letter = (a == 'AlignRight' and 'r') or (a == 'AlignCenter' and 'c') or 'l'
    spec[j] = textcols[j] and 'Y' or letter
  end
  local function row_latex(r, is_head)
    local cells = {}
    for j, cell in ipairs(r.cells) do
      local s = latex_blocks(cell.contents)
      if is_head and not textcols[j] and hw[j] > math.max(bw[j], 6) + 2 then
        local lw = 0
        for word in pandoc.utils.stringify(cell.contents):gmatch('%S+') do lw = math.max(lw, ulen(word)) end
        local w = math.max(bw[j], lw + 1, 6) * 0.52
        local al = spec[j] == 'r' and '\\raggedleft' or (spec[j] == 'c' and '\\centering' or '\\raggedright')
        s = string.format('\\parbox[b]{%.1fem}{%s %s}', w, al, s)
      end
      cells[#cells + 1] = s
    end
    return table.concat(cells, ' & ') .. ' \\\\'
  end
  local lines = {}
  for _, r in ipairs(head) do lines[#lines + 1] = row_latex(r, true) end
  local hw_sum = 0
  for j = 1, ncol do hw_sum = hw_sum + hw[j] end
  local hasHead = #lines > 0 and hw_sum > 0
  local out = {}
  local size = (total > 112 and not use_x) and '\\footnotesize' or '\\small'
  out[#out + 1] = size .. '\\setlength{\\tabcolsep}{4pt}'
  if use_x then
    out[#out + 1] = '\\begin{tabularx}{\\linewidth}{' .. table.concat(spec) .. '}\\toprule'
  else
    out[#out + 1] = (total > 100 and '\\resizebox{\\linewidth}{!}{' or '{') .. '\\begin{tabular}{' .. table.concat(spec) .. '}\\toprule'
  end
  if hasHead then
    for _, l in ipairs(lines) do out[#out + 1] = l end
    out[#out + 1] = '\\midrule'
  end
  for _, r in ipairs(body) do out[#out + 1] = row_latex(r, false) end
  out[#out + 1] = '\\bottomrule'
  out[#out + 1] = use_x and '\\end{tabularx}' or '\\end{tabular}}'
  return table.concat(out, '\n')
end

local function Pandoc(doc)
  local bl, out, i = doc.blocks, pandoc.List(), 1
  local in_refs = false
  local function close_refs()
    if in_refs then out:insert(pandoc.RawBlock('latex', '\\end{refslist}')); in_refs = false end
  end
  while i <= #bl do
    local b = bl[i]
    -- the source's \begingroup\small ... \endgroup wrappers only resize tables, which now size themselves
    while b and b.t == 'RawBlock' and (b.text:match('^\\begingroup') or b.text:match('^\\endgroup')) do
      i = i + 1; b = bl[i]
    end
    if not b then break end
    -- caption paragraph (optionally after a \needspace raw block) directly before a table
    local skip = 0
    if b.t == 'RawBlock' and b.text:match('^\\needspace') and is_caption(bl[i + 1]) and bl[i + 2] and bl[i + 2].t == 'Table' then
      skip = 1
    end
    local cap, tbl = nil, nil
    if is_caption(bl[i + skip]) and bl[i + skip + 1] and bl[i + skip + 1].t == 'Table' then
      cap, tbl = bl[i + skip], bl[i + skip + 1]
    elseif b.t == 'Table' then
      tbl = b
    end
    if tbl then
      local j = i + skip + (cap and 2 or 1)
      local parts = {'\\begin{table}[htbp]\\centering'}
      if cap then parts[#parts + 1] = '\\caption*{' .. caption_latex(cap) .. '}' end
      parts[#parts + 1] = table_latex(tbl)
      while bl[j] and bl[j].t == 'RawBlock' and bl[j].text:match('^\\endgroup') do j = j + 1 end
      if is_notes(bl[j]) then
        parts[#parts + 1] = '\\par\\smallskip\\parbox{\\linewidth}{\\footnotesize ' .. latex_inlines(bl[j].content) .. '}'
        j = j + 1
      end
      parts[#parts + 1] = '\\end{table}'
      out:insert(pandoc.RawBlock('latex', table.concat(parts, '\n')))
      i = j
    else
      if b.t == 'Header' then
        close_refs()
        out:insert(b)
        if b.level == 1 and pandoc.utils.stringify(b.content) == 'References' then
          out:insert(pandoc.RawBlock('latex', '\\begin{refslist}')); in_refs = true
        end
      elseif in_refs and b.t ~= 'Para' then
        close_refs(); out:insert(b)
      else
        out:insert(b)
      end
      i = i + 1
    end
  end
  close_refs()
  doc.blocks = out
  return doc
end

return {pass1, {Pandoc = Pandoc}}
