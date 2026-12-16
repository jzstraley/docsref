/*
 * Typo tolerance for Material's search.
 *
 * Material's search has no fuzzy matching by default, so "warfrin" finds
 * nothing. When a search comes back empty, retry it once with lunr's edit
 * distance operator (warfrin -> warfrin~1), which matches "warfarin".
 * The rewritten query stays visible in the search box.
 *
 * Leaves alone queries that already use operators (~ ^ * + - :) and terms
 * shorter than 4 characters, where one edit matches too many unrelated words.
 */
(function () {
  var NO_RESULTS = "No matching documents";

  function fuzzy(query) {
    return query.trim().split(/\s+/).map(function (term) {
      return term.length >= 4 && !/[~^*+\-:]/.test(term) ? term + "~1" : term;
    }).join(" ");
  }

  function attach() {
    var input = document.querySelector("[data-md-component=search-query]");
    var meta = document.querySelector(".md-search-result__meta");
    if (!input || !meta || meta.dataset.fuzzy) return;
    meta.dataset.fuzzy = "on";

    new MutationObserver(function () {
      var query = input.value;
      if (meta.textContent.trim() !== NO_RESULTS || !query.trim()) return;
      if (/[~^*+\-:]/.test(query)) return;            // already fuzzy/explicit
      var next = fuzzy(query);
      if (next === query) return;                     // nothing to loosen
      input.value = next;
      input.dispatchEvent(new KeyboardEvent("keyup", { bubbles: true }));
    }).observe(meta, { childList: true, characterData: true, subtree: true });
  }

  if (window.document$) document$.subscribe(attach);  // instant navigation
  else document.addEventListener("DOMContentLoaded", attach);
})();
