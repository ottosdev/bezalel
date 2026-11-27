---
id: {{module}}-NNN          # module folder + 3 digits: transactions-001
module: {{module}}          # folder name in bezalel/knowledge/modules/
source: {{file}}.md         # file in bezalel/knowledge/sources/
location: {{pages-or-section}}  # "pages 41-47" or "section 3.2 Installments"
kind: rule                  # rule | use-case | validation | table | reference
summary: {{one line}}       # in language.documents
tokens: {{approx}}
---

<!--
Template for one chunk in bezalel/knowledge/modules/<module>/chunks/<id>.md.
Filled by /bezalel:ingest.
- Frontmatter keys stay in English. The summary is in language.documents.
- The body is a LITERAL excerpt of the source, in its original language.
  Never summarize, rewrite, reorder or translate it: a business rule must stay
  exactly as the client wrote it. Fix only conversion noise (broken line
  wraps, page headers and footers, page numbers).
- Cut by topic first: one chapter, use case, rule or table per chunk.
- Size: aim for 2-4k tokens. If a topic is longer, split it at a sub-topic
  boundary. Never split a table, a numbered rule or a list in the middle.
- If a topic belongs to two modules, keep it in the main one and list it in
  the other module's index. Never copy the text twice.
- Ids are never reused or renumbered: other files cite them.
- Remove these comments once the file is filled.
-->

# {{topic title, as in the source}}

{{literal excerpt from the source}}
