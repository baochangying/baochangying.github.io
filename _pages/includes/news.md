# 📢 News

<style>
.news-toggle-btn {
  border: 1px solid #224b8d;
  background: #fff;
  color: #224b8d;
  padding: 4px 10px;
  font-size: 0.9rem;
  cursor: pointer;
  margin: 4px 0 10px;
  transition: background-color 120ms ease, color 120ms ease, border-color 120ms ease;
}
.news-toggle-btn.is-active {
  background: #224b8d;
  color: #fff;
  border-color: #224b8d;
}
.news-toggle-btn:hover {
  background: #224b8d;
  color: #fff;
  border-color: #224b8d;
}
.news-year.is-hidden {
  display: none;
}
.news-model-toggle {
  display: inline-block;
  padding: 0 4px;
  border: 0;
  background: transparent;
  color: #000;
  font-size: 12px;
  cursor: pointer;
  vertical-align: baseline;
}
.news-model-toggle:focus-visible { outline: 2px solid #224b8d; outline-offset: 2px; }
.news-model-announcement ul[hidden] { display: none; }
</style>

* <span style="font-size:12px;color:#FFFFFF;background-color:#007ec6;padding:1px 5px 1.5px 5px;">2026/12/17</span> <strong>[ICLR]</strong> Our paper “Minimax Sample Complexity of Full and Low-Rank Bilinear Attention Score Estimation” got accepted for ICLR 2027!

<!-- <div id="news-older" class="news-year is-hidden" markdown="1"></div>
<button type="button" class="news-toggle-btn" data-target="news-older" aria-controls="news-older" aria-expanded="false">Show more</button> -->

<script>
(function () {
  var btn = document.querySelector(".news-toggle-btn");
  var panel = document.getElementById("news-older");
  if (!btn || !panel) return;
  function setExpanded(expanded) {
    panel.classList.toggle("is-hidden", !expanded);
    btn.classList.toggle("is-active", expanded);
    btn.setAttribute("aria-expanded", expanded ? "true" : "false");
    btn.textContent = expanded ? "Show less" : "Show more";
  }
  btn.addEventListener("click", function () {
    setExpanded(panel.classList.contains("is-hidden"));
  });
  setExpanded(false);
})();
</script>

<script>
(function () {
  document.querySelectorAll('.news-model-toggle').forEach(function (button) {
    var content = document.getElementById(button.getAttribute('aria-controls'));
    if (!content) return;
    button.addEventListener('click', function () {
      var expanded = button.getAttribute('aria-expanded') !== 'true';
      button.setAttribute('aria-expanded', String(expanded));
      button.setAttribute('aria-label', (expanded ? 'Hide' : 'Show') + ' model announcements');
      button.querySelector('span').textContent = expanded ? '▼' : '▶';
      content.hidden = !expanded;
    });
  });
})();
</script>
