/* KorChris 기술 정리노트 — Material for MkDocs 보조 스크립트
   하는 일: 글 읽는 만큼 상단에 빨간 진행 바를 채운다.
   적용: mkdocs.yml 의 extra_javascript 에 javascripts/korchris.js 추가 */

(function () {
  "use strict";

  function makeProgressBar() {
    var bar = document.getElementById("korchris-progress");
    if (bar) return bar;
    bar = document.createElement("div");
    bar.id = "korchris-progress";
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    return bar;
  }

  function updateProgress() {
    var bar = makeProgressBar();
    var doc = document.documentElement;
    var max = doc.scrollHeight - doc.clientHeight;
    var ratio = max > 0 ? doc.scrollTop / max : 0;
    bar.style.width = (ratio * 100).toFixed(2) + "%";
  }

  document.addEventListener("DOMContentLoaded", function () {
    makeProgressBar();
    updateProgress();
  });
  window.addEventListener("scroll", updateProgress, { passive: true });
  window.addEventListener("resize", updateProgress);
})();
