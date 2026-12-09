-- Keep the repository Markdown as the source of truth. The Quarto wrappers
-- are next to their READMEs, so relative images and downloadable files work
-- without changing the original documents.
local pages = {
  ["README.md"] = "project.html",
  ["BIBLIO_README.md"] = "index.html",
  ["README_CreateAnalyzeData.md"] = "index.html",
  ["README_CreatePlaceRegister.md"] = "index.html",
  ["README_extractData.md"] = "index.html",
  ["README_Visualisation.md"] = "index.html",
  ["README_Step1_Model.md"] = "model.html",
  ["README_Step2_CSVimport.md"] = "csv-import.html",
  ["README_Step3_Visualisation.md"] = "visualisation.html"
}

local function website_link(link)
  if link.target:match("^%a[%w+.-]*:") or link.target:match("^#") then
    return link
  end
  local path, suffix = link.target:match("^([^?#]*)(.*)$")
  local filename = path:match("([^/]+)$")
  if pages[filename] then
    link.target = path:sub(1, #path - #filename) .. pages[filename] .. suffix
  end
  return link
end

function Pandoc(doc)
  local removed_title = false
  local uses_readme = doc.meta["readme-source"] ~= nil
  doc.blocks = doc.blocks:walk({
    Header = function(header)
      if uses_readme and not removed_title and header.level == 1 then
        removed_title = true
        return {}
      end
      return header
    end,
    Link = website_link
  })
  return doc
end
