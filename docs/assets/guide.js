"use strict";
const $ = id => document.getElementById(id);
const content = $("content");
const nav = $("navigation");
const query = $("query");
const menu = $("menu");
let lang, route, chapters, skills, rules, announcement;
const searchText = new Map();
const t = (en, pl) => lang === "pl" ? pl : en;
const escapeText = text => text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;");
const href = (path, code = lang) => "#" + code + "/" + path;
const icon = d => '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="' + d + '"/></svg>';
const arrow = icon("M9 6l6 6-6 6");
const pages = {
  map: ["Skill map", "Mapa skilli"],
  why: ["Why it works", "Podstawy i zasady"],
  scale: ["Sizes and scales", "Wymiary i skale"],
  audit: ["Review method", "Metoda oceny"],
  guide: ["Review sheet", "Arkusz oceny"],
  install: ["Installation", "Instalacja"],
  antipatterns: ["Anti-patterns", "Antywzorce"],
  principles: ["Usability", "Użyteczność"],
  foundations: ["Visual design", "Wygląd i układ"],
  components: ["Components", "Komponenty"],
  patterns: ["Tasks and content", "Zadania i treść"],
  accessibility: ["Web accessibility", "Dostępność stron"],
  platforms: ["Native apps", "Aplikacje natywne"]
};
const names = {
  design: ["Design a task", "Projektowanie", "Plan the path, decisions and states before building.", "Zaplanuj, co użytkownik zobaczy i jakie decyzje podejmie.", "M4 20l5-1L21 7l-4-4L5 15zM14 6l4 4M4 20h15", "principles foundations patterns platforms"],
  critique: ["Design critique", "Krytyka projektu", "Compare directions and decide what to preserve or change.", "Porównaj pomysły i ustal, co warto zachować lub zmienić.", "M3 4h18v13H8l-5 4zM7 9h10M7 13h6", "antipatterns principles foundations"],
  implementation: ["Implement a design", "Wdrożenie", "Turn the design into a working flow with shared components.", "Połącz gotowe elementy w działającą całość.", "M7 6l-6 6 6 6m10-12 6 6-6 6M14 3l-4 18", "components foundations patterns accessibility platforms principles"],
  qa: ["Review the interface", "Ocena całego interfejsu", "Plan the scope, combine evidence and decide what still needs work.", "Ustal zakres, zbierz dowody i wskaż, co wymaga poprawy.", "M8 5H4v16h16V5h-4M8 3h8v4H8zM8 14l3 3 6-6", "principles foundations components patterns accessibility platforms"],
  "visual-qa": ["Visual quality", "Jakość wizualna", "Typography, alignment, colour, spacing and shape", "Typografia, wyrównanie, kolory, odstępy i kształty", "M3 4h18v16H3zM3 9h18M10 9v11", "foundations accessibility patterns principles"],
  "usability-qa": ["Usability", "Użyteczność", "Decisions, mistakes, recovery and effort", "Decyzje, pomyłki, powrót do zadania i nakład pracy", "M5 7a2 2 0 1 1 0-4 2 2 0 1 1 0 4M5 7v5q0 7 7 7h8m-4-4 4 4-4 4M5 13q0-5 5-5h10", "principles patterns"],
  "accessibility-qa": ["Accessibility", "Dostępność", "Keyboard, spoken feedback, contrast and focus", "Klawiatura, odczyt głosowy, kontrast i fokus", "M12 6a2 2 0 1 1 0-4 2 2 0 1 1 0 4M3 8q9 3 18 0M12 10v4m-5 8 5-8 5 8", "accessibility platforms components foundations"],
  "responsive-qa": ["Responsive layout", "Responsywność", "Windows, panels, text scaling and touch", "Okna, panele, powiększanie tekstu i dotyk", "M11 18H3V4h18v4M14 9h7v12h-7zM6 21h5", "foundations platforms accessibility"],
  "content-qa": ["Content", "Treść i język", "Labels, errors, translations and numbers", "Etykiety, błędy, tłumaczenia i zapis liczb", "M4 5h16M4 10h11M4 15h16M4 20h8", "patterns accessibility principles"],
  "system-qa": ["Design system", "Spójność systemu", "Shared styles, components and local exceptions", "Wspólne style, komponenty i lokalne wyjątki", "M12 2l10 5-10 5L2 7zM2 12l10 5 10-5M2 17l10 5 10-5", "patterns components foundations"]
};
const title = page => page === "license" ? t("License","Licencja") : t(...(pages[page] || names[page]));
const row = (key, extra = "") => {
  const [en, pl, desc, opis, symbol] = names[key];
  const mark = key.endsWith("-qa") ? icon(symbol) : '<span class="symbol">' + icon(symbol) + '</span>';
  return `<a class="row ${extra}" href="${href(key)}">${mark}<span><strong>${t(en,pl)}</strong><small>${t(desc,opis)}</small></span><span class="go">${arrow}</span></a>`;
};
function heading(name, intro = "") {
  return `<h1>${name}</h1>` + (intro ? `<p class="lead">${intro}</p>` : "");
}
const inline = source => escapeText(source)
  .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
  .replace(/`([^`]+)`/g, "<code>$1</code>")
  .replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_,label,path) => {
    if (path.startsWith("https://")) return `<a href="${path}">${label}</a>`;
    if (path.endsWith("measure.js")) return `<a download="measure.js" href="data:text/javascript;charset=utf-8,${encodeURIComponent(catalog.measure)}">${label}</a>`;
    const topic = path.split("/").pop().split(".")[0];
    return `<a href="${href(topic)}">${label}</a>`;
  });
function rule([id, test, expected, proof], expanded = false) {
  const prompt = test.replace(/^\[(AA?)\]\([^)]+\) /, "");
  const url = test.match(/^\[AA?\]\((https:[^)]+)\) /)?.[1];
  const source = url ? `<p><a href="${url}">${t("Source criterion","Treść kryterium")} · ${test.slice(1,test.indexOf("]"))}</a></p>` : "";
  const section=rules.find(r=>r.data[0]===id).chapter;
  const permalink=`<p><a href="${href(section)}/${id}">${title(section)} · ${id}</a></p>`;
  return `<details id="${id}" ${expanded ? "open" : ""}><summary><span class="id">${id}</span><span>${inline(prompt)}</span></summary>
    <p><b>${t("Pass when","Warunek zaliczenia")}</b>${inline(expected)}</p>
    <p><b>${t("Evidence","Dowód")}</b>${inline(proof)}</p>${source}${permalink}</details>`;
}
const cells = line => line.split("|").slice(1,-1).map(s => s.trim());
function renderText(text) {
  const lines = text.split("\n");
  let html = "";
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];
    if (!line || line.startsWith("# ") || line.startsWith("| ID ") || line.startsWith("|-") || line.startsWith("[Review procedure]") || line.startsWith("[Procedura oceny]")) continue;
    if (line.startsWith("| ")) html += rule(cells(line));
    else if (line.startsWith("## ")) html += "<h2>"+inline(line.slice(3))+"</h2>";
    else if (line.startsWith("```")) {
      const code = [];
      while (++i < lines.length && !lines[i].startsWith("```")) code.push(lines[i]);
      html += "<pre>"+escapeText(code.join("\n"))+"</pre>";
    } else if (/^(-|\d+\.) /.test(line)) {
      const ordered = line[0] !== "-";
      const pattern = ordered ? /^\d+\. / : /^- /;
      html += ordered ? "<ol>" : "<ul>";
      do { html += "<li>"+inline(lines[i++].replace(pattern, ""))+"</li>"; } while (pattern.test(lines[i]));
      i--;
      html += ordered ? "</ol>" : "</ul>";
    } else html += '<p>'+inline(line)+'</p>';
  }
  return html;
}
function link(key, count="", symbol="") {
  return `<a href="${href(key)}" ${key === route ? 'aria-current="page"' : ""}>${symbol}${title(key)}${count ? "<small>"+count+"</small>" : ""}</a>`;
}
const checkControls = () => `<div class="actions"><button id="expand">${t("Expand all","Rozwiń listę")}</button><button id="collapse">${t("Collapse all","Zwiń listę")}</button></div>`;
function scale() {
  const sample = (label,html) => `<div class="sample"><code>${label}</code>${html}</div>`;
  return heading(title("scale"),t("Start with these sizes when the product has no scale. Replace them with its own roles and test the result.","Jeśli produkt ma już własną skalę, użyj jej. W pozostałych przypadkach zacznij od tych wartości i sprawdź, czy treść jest czytelna.")) +
    `<h2>${t("Type size / line height","Rozmiar pisma / interlinia")}</h2><p>${t("At default size, 16/24 gives a line of 16 px type 24 px of height.","Przy domyślnych ustawieniach 16/24 oznacza pismo 16 px w wierszu o wysokości 24 px.")}</p>` +
    [[32,40],[24,32],[20,28],[16,24],[14,20],[12,16]].map(([size,height],i) =>
      sample(size+"/"+height,`<span style="font-size:${size/16}rem;line-height:${height/size};font-weight:${i<3?600:400}">${t("The quick brown fox","Zażółć gęślą jaźń")}</span>`)).join("") +
    `<h2>${t("Spacing","Odstępy")}</h2>` +
    [[4,"Label to field","Etykieta i pole"],[8,"Icon to label","Ikona i podpis"],[16,"Fields","Pola"],[24,"Groups","Grupy"],[48,"Sections","Sekcje"]].map(([n,en,pl])=>sample(n+" px",`<i style="width:${n}px"></i>${t(en,pl)}`)).join("") +
    `<h2>${t("Corner radius","Promienie narożników")}</h2>` +
    [[4,"Tag","Znacznik"],[8,"Control","Kontrolka"],[12,"Card","Karta"],[16,"Dialog","Okno"]].map(([n,en,pl])=>sample(n+" px",`<i class="corner" style="border-radius:${n}px"></i>${t(en,pl)}`)).join("") +
    `<h2>${t("Grid","Siatka")}</h2>` +
    [4,8,12].map((n,i)=>sample(n+" ×",`<span class="grid" style="--n:${n};--g:${16+i*4}px">${"<i></i>".repeat(n)}</span>${t("Suggested gap","Zalecany odstęp")} ${16+i*4} px`)).join("") +
    `<div class="prose"><p>${t("Read how to size columns, check targets and measure actual spacing.","Zobacz, jak obliczyć szerokość kolumn, sprawdzić cele dotykowe i zmierzyć odstępy.")} ${link("foundations")}</p></div>`;
}
const goals = {
  design: ["Design the path from an empty form to a saved record. Show how to recover from one error.", "Zaprojektuj drogę od pustego formularza do zapisanego wpisu. Pokaż, jak poprawić jeden błąd."],
  critique: ["Does the large date on this event page help people pick a performance? Compare two treatments and preserve the character of the poster.", "Czy duża data na stronie wydarzenia pomaga wybrać spektakl? Porównaj dwa warianty i zachowaj charakter plakatu."],
  implementation: ["Implement the approved form. Keep valid values after an error and check the saved result after reopening.", "Wdróż uzgodniony formularz. Zachowaj poprawne dane po błędzie i sprawdź zapis po ponownym otwarciu."],
  qa: ["Review saving a record from start to finish. Include retry and return. Separate confirmed failures from missing evidence.", "Oceń cały proces zapisu wpisu, w tym ponowienie i powrót. Oddziel potwierdzone błędy od brakujących dowodów."],
  "visual-qa": ["Check the hierarchy, label spacing and text contrast in the form. Give actual measurements.", "Sprawdź hierarchię, odstępy etykiet i kontrast tekstu w formularzu. Podaj pomiary."],
  "usability-qa": ["Check how someone corrects a mistake and returns to a draft. Record each unnecessary decision.", "Sprawdź, jak można poprawić pomyłkę i wrócić do szkicu. Zapisz każdą zbędną decyzję."],
  "accessibility-qa": ["Complete the form by keyboard. Check the focus and what the screen reader announces after a mistake.", "Wypełnij formularz klawiaturą. Sprawdź fokus i to, co czytnik odczyta po błędzie."],
  "responsive-qa": ["Compare long labels at 320 CSS px and in a narrow side panel. Check text resizing and the last action.", "Porównaj długie podpisy przy 320 px CSS i w wąskim panelu bocznym. Sprawdź powiększenie tekstu i ostatnie działanie."],
  "content-qa": ["Compare the field names, help and errors in PL and EN. Flag corrections you cannot follow.", "Porównaj nazwy pól, pomoc i błędy w PL i EN. Wskaż porady, których nie da się wykonać."],
  "system-qa": ["Trace the field gap to its definition. Compare both themes with the product’s spacing scale.", "Znajdź źródło odstępu między polami. Porównaj oba motywy ze skalą odstępów produktu."]
};
const reasons = {
  antipatterns: ["Compare what the design gains and loses when you change one thing. Keep choices that serve the experience.", "Zmień jeden element i sprawdź, co projekt zyskuje, a co traci. Zachowaj to, co służy odbiorcy."],
  principles: ["A person can finish slowly or by accident. Separate the outcome, effort and experience.", "Zadanie można ukończyć powoli albo przypadkiem. Oddziel wynik, wysiłek i odczucia."],
  foundations: ["Spacing tells us what belongs together. Type and colour guide the eye. Compare measured relationships with the intended order.", "Odstęp sugeruje, co do siebie należy. Pismo i kolor kierują wzrokiem. Porównaj pomiary z zamierzoną kolejnością."],
  components: ["The same control can work with a mouse and fail with a keyboard. Test each state where people actually see it.", "Ta sama kontrolka może działać pod myszą i zawodzić przy obsłudze klawiaturą. Sprawdź każdy stan w miejscu użycia."],
  patterns: ["A single screen cannot show whether a filter survives a return or whether retrying saves twice.", "Jeden ekran nie pokaże, czy po powrocie zostanie filtr ani czy ponowienie utworzy duplikat."],
  accessibility: ["Follow the task from start to finish. A visible change may be silent to a screen reader.", "Przejdź zadanie od początku do końca. Zmiana widoczna na ekranie może pozostać niezauważona przez czytnik."],
  platforms: ["The operating system controls text size, navigation and gestures. Test where the app meets the system.", "System steruje rozmiarem pisma, nawigacją i gestami. Sprawdź, jak aplikacja z nim współpracuje."]
};
function page(route) {
  if (route === "map") return heading(t("Skill map","Mapa skilli"),t("Choose what you want the agent to do. Each skill includes instructions and the checks you can use to verify the result.","Wybierz zadanie dla agenta. Przy każdym skillu znajdziesz instrukcję i listę zasad, według których sprawdzisz wynik.")) +
    '<div class="tree">'+row("design")+row("critique")+row("implementation")+row("qa","root")+'<div class="branch">'+Object.keys(names).filter(k=>k.endsWith("-qa")).map(k=>row(k)).join("")+"</div></div>";
  if (route === "scale") return scale();
  if (route === "install") return heading(title(route)) +
    `<div class="prose"><ol>
    <li><a href="https://github.com/t13foundation/t13-ui-standard/releases">${t("Check available releases","Sprawdź dostępne wydania")}</a>. ${t("Use a matching 1.1.0 skills archive or export a local copy below.","Rozpakuj archiwum skilli 1.1.0 lub skorzystaj z lokalnej kopii według instrukcji poniżej.")}</li>
    <li>${t("Copy each selected folder into your agent’s skills directory. Keep SKILL.md, references, scripts if present and LICENSE together.","Skopiuj całe foldery wybranych skilli do katalogu skilli agenta. Zachowaj pliki SKILL.md i LICENSE, folder references oraz folder scripts, jeśli jest w zestawie.")}</li>
    <li>${t("Open a new conversation and use the exact name from the","Otwórz nową rozmowę i użyj dokładnej nazwy z sekcji")} ${link("map")}.</li></ol>
    <h2>${t("From a local copy","Z kopii lokalnej")}</h2><p>${t("From the repository folder, choose a new destination.","W katalogu repozytorium wskaż nowy folder docelowy.")}</p><pre>python3 tools/review.py export ../t13-ui-skills</pre></div>`;
  if (Object.hasOwn(skills,route)) {
    const key="t13-ui-"+route;
    const prompt=t(...goals[route]);
    return heading(title(route))+
      `<div class="codebar"><p id="skill"><code>${key}</code> ${prompt}</p><button id="copy">${t("Copy prompt","Kopiuj polecenie")}</button></div>
      <h2>${t("Relevant checklists","Powiązane listy kontrolne")}</h2><div class="actions">${[...new Set([...names[route][5].split(" "),"antipatterns"])].map(k=>link(k)).join("")}</div>
      <h2>${t("Agent instructions","Instrukcja dla agenta")}</h2>
      <div class="prose">${renderText(skills[route])}</div>
      <div class="actions">${link("map")}${link("why")}${link("audit")}${link("guide")}</div>`;
  }
  if (route === "license") return heading(t("License","Licencja")) +
    '<div class="prose" lang="en">' + catalog.license.trim().split("\n\n").map(p=>"<p>"+escapeText(p).replaceAll("\n","<br>")+"</p>").join("")+"</div>";
  const doc = chapters[route];
  const count = rules.filter(r=>r.chapter===route).length;
  const body = renderText(doc);
  const jump = count && body.indexOf("<details ") > 800
    ? `<button id="jump">${t("Jump to checks","Przejdź do prób")} (${count})</button>` : "";
  return heading(title(route), count ? t(...reasons[route]) : "") + jump +
    '<div class="prose">'+(count ? body.replace("<details ",checkControls()+"<details ") : body)+'</div>';
}
function closeMenu() {
  nav.classList.remove("open");
  menu.setAttribute("aria-expanded","false");
}
function typeset() {
  const walker = document.createTreeWalker(document.querySelector(".layout"), NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const node = walker.currentNode;
    if (node.parentElement.closest("code,pre,.id,.prose[lang=en]")) continue;
    if (lang === "pl") node.data = node.data.replace(/(?<![^\s(„«“])([aiouwz]) (?=\S)/gi,"$1\u00a0");
    node.data = node.data.replace(/(\d) (px|dp|pt|sp|rem|em|ch|s|ms)\b/g,"$1\u00a0$2");
  }
}
history.scrollRestoration = "manual";
function navigate(initial = false, saved = null) {
  const [code,path,anchor] = location.hash.slice(1).split("/");
  lang = ["en","pl"].includes(code) ? code : navigator.language.startsWith("pl") ? "pl" : "en";
  route = path === "license" || Object.hasOwn(pages,path) || Object.hasOwn(names,path) ? path : "map";
  ({docs:chapters,skills}=catalog[lang]);
  rules = Object.entries(chapters).flatMap(([chapter,text])=>text.split("\n").filter(l=>/^\| [A-Z]+-\d/.test(l)).map(line=>({chapter,data:cells(line)})));
  const currentRule = rules.find(r=>r.chapter===route && r.data[0]===anchor);
  document.documentElement.lang = lang;
  document.title = title(route)+" · T13 UI Standard";
  $("skip").textContent=t("Skip to content","Przejdź do treści");
  $("brand").href=href("map");
  for (const code of ["pl","en"]) {
    $(code).href=href(route,code)+(currentRule ? "/"+anchor : "");
    $(code).removeAttribute("aria-current");
  }
  $(lang).setAttribute("aria-current","true");
  clearTimeout(announcement);
  $("status").textContent="";
  query.value="";
  query.placeholder=t("Search","Szukaj");
  query.setAttribute("aria-label",t("Search the guide","Szukaj w indeksie"));
  const items = Object.keys(pages);
  const symbols = [
    "M9 3h6v5H9zM3 16h6v5H3zM15 16h6v5h-6zM12 8v4M6 16v-4h12v4",
    "M12 6C8 3 6 3 2 4v15c4-1 6-1 10 2 4-3 6-3 10-2V4c-4-1-6-1-10 2v15",
    "M2 16L16 2l6 6-14 14zM6 12l2 2m1-5 3 3m0-6 2 2",
    "M9 5H5v16h14V5h-4M9 3h6v4H9zM8 14l3 3 5-6",
    "M3 5h18v14H3zM6 10l3 2-3 2m6 0h5",
    "M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"
  ];
  nav.innerHTML=items.slice(0,6).map((k,i)=>link(k,"",icon(symbols[i]))).join("")+
    `<h2>${t("Checklists","Listy kontrolne")} · ${rules.length}</h2>`+items.slice(6).map(k=>link(k,rules.filter(r=>r.chapter===k).length)).join("")+
    `<footer>v1.1.0 · <a href="${href("license")}">MITNC-1.1</a></footer>`;
  closeMenu();
  content.innerHTML=page(route);
  typeset();
  if (saved?.term) {
    query.value=saved.term;
    search();
  }
  for (const id of saved?.expanded || []) {
    const item=$(id);
    if (item?.tagName==="DETAILS") item.open=true;
  }
  if (currentRule && !saved?.term) {
    const item=$(anchor);
    item.open=true;
    item.querySelector("summary").focus({preventScroll:true});
    item.scrollIntoView({block:"start"});
  } else if (!initial) {
    const last=[...content.querySelectorAll("a")].find(el=>el.hash===saved?.link);
    (last || content).focus({preventScroll:true});
    window.scrollTo(0,saved?.y || 0);
  }
}
function search() {
  const term=query.value.trim().toLowerCase();
  if (!term) {
    navigate(true);
    query.focus();
    $("status").textContent=t("Search cleared","Wyczyszczono wyszukiwanie");
    return;
  }
  closeMenu();
  const matches = text => text.toLowerCase().replaceAll("\u00a0"," ").includes(term);
  if (!searchText.has(lang)) {
    const index = {};
    for (const key of [...Object.keys(pages), "license"]) {
      const fragment=document.createElement("template");
      fragment.innerHTML=page(key);
      fragment.content.querySelectorAll("details,.actions,button").forEach(node=>node.remove());
      index[key]=fragment.content.textContent;
    }
    searchText.set(lang,index);
  }
  const docs=Object.entries(searchText.get(lang)).filter(([key,text])=>matches(title(key))||matches(text)).map(([key])=>key);
  const found = Object.keys(skills).filter(k=>matches("t13-ui-"+k+" "+title(k)+" "+t(names[k][2],names[k][3])+" "+skills[k]));
  const exact=rules.find(r=>r.data[0].toLowerCase()===term);
  const results=exact ? [exact] : rules.filter(r=>matches(r.data.join(" ")));
  if (exact) { docs.length=0; found.length=0; }
  const count=docs.length+found.length+results.length;
  nav.querySelector("[aria-current]")?.removeAttribute("aria-current");
  const label=t("Results","Wyniki")+" · "+count;
  clearTimeout(announcement);
  announcement=setTimeout(()=>{ $("status").textContent=label; }, 300);
  content.innerHTML=heading(label)+
    (count ? "" : `<p class="lead">${t("Try a shorter phrase or an ID such as VIS-02.","Wpisz krótszą frazę lub numer, np. VIS-02.")}</p>`)+
    (docs.length ? '<div class="actions">'+docs.map(k=>link(k)).join("")+"</div>" : "")+
    found.map(k=>row(k)).join("")+
    (results.length ? checkControls() : "")+results.map(r=>rule(r.data,results.length===1)).join("");
  typeset();
}
query.addEventListener("input", search);
menu.onclick=()=>{
  const open = nav.classList.toggle("open");
  menu.setAttribute("aria-expanded",String(open));
};
document.addEventListener("keydown",event=>{
  if (event.key!=="Escape") return;
  if (nav.classList.contains("open")) { closeMenu(); menu.focus(); }
  else if (query.value) { query.value=""; search(); query.focus(); }
});
document.addEventListener("click",async event=>{
  const target=event.target;
  const a=target.closest("a");
  if (a?.id==="skip") { event.preventDefault(); closeMenu(); content.focus(); return; }
  if (a?.hash && a.getAttribute("href").startsWith("#") &&
      !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
    event.preventDefault();
    const previous={
      term:query.value, y:scrollY, link:a.hash,
      expanded:[...content.querySelectorAll("details[open]")].map(d=>d.id)
    };
    const translate=a.id==="pl" || a.id==="en";
    if (a.hash!==location.hash || (query.value && !translate)) {
      history.replaceState(previous,"");
      history.pushState(null,"",a.hash);
    }
    const prefix=query.value.trim().toUpperCase();
    const byId=prefix.includes("-") && rules.some(r=>r.data[0].startsWith(prefix));
    const translated=translate ? {...previous,link:null,term:byId ? query.value : ""} : null;
    navigate(false,translated);
  }
  if (target.id==="jump") {
    const start=$("expand");
    start?.focus({preventScroll:true});
    start?.scrollIntoView({block:"center"});
  }
  if (target.id==="expand" || target.id==="collapse") {
    content.querySelectorAll("details").forEach(d=>d.open=target.id==="expand");
  }
  if (target.id==="copy") {
    try {
      await navigator.clipboard.writeText($("skill").textContent);
      target.textContent=t("Copied","Skopiowano");
    } catch {
      getSelection().selectAllChildren($("skill"));
      target.textContent=t("Use the copy shortcut","Użyj skrótu kopiowania");
    }
    $("status").textContent=target.textContent;
  }
});
window.addEventListener("popstate",event=>navigate(false,event.state));
navigate(true);
