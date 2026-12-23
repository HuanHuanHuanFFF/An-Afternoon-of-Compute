"use strict";
const box = document.querySelector("#q");
const group = document.querySelector("#field");
const statusLine = document.querySelector("#count");
const normalize = text => text.normalize("NFKC").toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, " ").trim();
const rows = Array.from(document.querySelectorAll(".records li"), node =>
  ({node, field:node.dataset.field, content:normalize(node.innerText+" "+node.dataset.search)}));
function filterRows() {
  const terms = normalize(box.value).split(/\s+/);
  let count = 0;
  for (const row of rows) {
    const keep = (!group.value || group.value === row.field) && terms.every(term => row.content.includes(term));
    row.node.hidden = !keep;
    if (keep) count++;
  }
  statusLine.textContent = count ? count+" / "+rows.length+" records · 条目" : "No matches · 请减少关键词或选择全部领域";
}
box.addEventListener("input",filterRows);
group.addEventListener("change",filterRows);
box.value = new URLSearchParams(location.search).get("q") || "";
filterRows();
