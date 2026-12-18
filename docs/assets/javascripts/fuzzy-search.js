/*
 * Typo tolerance for Material's search.
 *
 * Material's search has no typo tolerance, so "warfrin" finds nothing.
 * When a finished query comes back empty, retry it once with lunr's edit
 * distance operator (warfrin -> warfrin~1), which matches "warfarin".
 *
 * The retry only runs after the reader stops typing (PAUSE_MS) and only if
 * the box still holds the query that failed, so a half-typed word is never
 * rewritten while typing. If the reader edits the box after a retry, the
 * ~1 suffixes are removed first, so their keystrokes land on what they
 * actually typed (fixes "pericardit~1is").
 *
 * Leaves alone queries that already use operators (~ ^ * + - :) and terms
 * shorter than 5 characters, where one edit matches too many unrelated words.
 */
(function () {
  var NO_RESULTS = "No matching documents";
  var PAUSE_MS = 700;
  var OPERATORS = /[~^*+\-:]/;

  function fuzzy(query) {
    return query.trim().split(/\s+/).map(function (term) {
      return term.length >= 5 && !OPERATORS.test(term) ? term + "~1" : term;
    }).join(" ");
  }

  function attach() {
    var input = document.querySelector("[data-md-component=search-query]");
    var meta = document.querySelector(".md-search-result__meta");
    if (!input || !meta || meta.dataset.fuzzy) return;
    meta.dataset.fuzzy = "on";

    var timer = null;
    var typed = null;      // what the reader typed, while a retry is shown
    var rewritten = null;  // the retry query now in the box

    function search() {
      input.dispatchEvent(new KeyboardEvent("keyup", { bubbles: true }));
    }

    // Before any edit (typing, delete, paste), put back what the reader typed.
    function restore() {
      clearTimeout(timer);
      if (rewritten !== null && input.value === rewritten) {
        var all = input.selectionStart === 0 && input.selectionEnd === rewritten.length;
        var start = Math.min(input.selectionStart, typed.length);
        var end = Math.min(input.selectionEnd, typed.length);
        input.value = typed;
        if (all) input.setSelectionRange(0, typed.length);   // select-all kept
        else input.setSelectionRange(start, end);
      }
      typed = rewritten = null;
    }
    input.addEventListener("beforeinput", restore);
    input.addEventListener("keydown", function (e) {
      if (e.key.length === 1 || e.key === "Backspace" || e.key === "Delete") {
        if (!e.ctrlKey && !e.metaKey) restore();
      }
    });

    new MutationObserver(function () {
      clearTimeout(timer);
      var query = input.value;
      if (meta.textContent.trim() !== NO_RESULTS || !query.trim()) return;
      if (OPERATORS.test(query)) return;              // already fuzzy/explicit
      var next = fuzzy(query);
      if (next === query) return;                     // nothing to loosen
      timer = setTimeout(function () {
        if (input.value !== query) return;            // reader kept typing
        typed = query;
        rewritten = next;
        input.value = next;
        search();
      }, PAUSE_MS);
    }).observe(meta, { childList: true, characterData: true, subtree: true });
  }

  if (window.document$) document$.subscribe(attach);  // instant navigation
  else document.addEventListener("DOMContentLoaded", attach);
})();
