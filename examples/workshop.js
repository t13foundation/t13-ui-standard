"use strict";
const byId = id => document.getElementById(id);
let pl = location.hash === "#pl";
let view = 0;
const t = (en, polish) => pl ? polish : en;
const surface = byId("surface");
const faulty = () => byId("fault").checked;

function inventory() {
  const all = t("All", "Dowolny");
  const open = t("Open", "Otwarte");
  const done = t("Closed", "Zamknięte");
  const rows = [
    [t("Replace a lamp", "Wymiana lampy"), open, 12],
    [t("Repair a shelf", "Naprawa półki"), done, 40],
    [t("Paint a door", "Malowanie drzwi"), open, 25]
  ];
  surface.innerHTML = `<h2 id="heading">${t("Repair costs", "Koszty napraw")}</h2>
    <label>${t("Status", "Stan")} <span class="choice"><select id="filter">${[all, open, done].map(s => `<option>${s}</option>`).join("")}</select></span></label>
    <div class="table-scroll" role="region" aria-label="${t("Cost breakdown", "Zestawienie kosztów")}" tabindex="0"><table aria-labelledby="heading"><thead><tr><th scope="col">${t("Task", "Zadanie")}</th><th scope="col">${t("Status", "Stan")}</th><th scope="col">${t("Cost", "Koszt")}</th></tr></thead><tbody></tbody></table></div>
    <p role="status" id="total"></p>`;
  function update() {
    const choice = byId("filter").value;
    const visible = rows.filter(row => choice === all || row[1] === choice);
    surface.querySelector("tbody").innerHTML = visible.map(row =>
      "<tr>" + row.map(cell => `<td>${cell}</td>`).join("") + "</tr>").join("");
    const sum = (faulty() ? rows : visible).reduce((n, row) => n + row[2], 0);
    byId("total").textContent = t("Total for visible rows", "Suma widocznych wierszy") + " · " + sum;
  }
  byId("filter").onchange = update;
  update();
}

function booking() {
  let seats = "";
  const title = text => {
    surface.innerHTML = `<h2 tabindex="-1" id="heading">${text}</h2>`;
    byId("heading").focus();
  };
  function edit() {
    surface.innerHTML = `<h2 id="heading">${t("Reserve seats", "Rezerwacja miejsc")}</h2>
      <form novalidate><label for="seats">${t("Number of seats (1–4)", "Liczba miejsc (1–4)")}</label>
      <input id="seats" inputmode="numeric" required aria-describedby="error">
      <p id="error" role="alert"></p><button class="primary">${t("Review", "Sprawdź")}</button></form>`;
    const field = byId("seats");
    field.value = seats;
    field.oninput = () => {
      field.removeAttribute("aria-invalid");
      byId("error").textContent = "";
    };
    surface.querySelector("form").onsubmit = event => {
      event.preventDefault();
      seats = field.value.trim();
      if (!/^[1-4]$/.test(seats)) {
        field.setAttribute("aria-invalid", "true");
        byId("error").textContent = faulty() ? t("Error", "Błąd") :
          t("Number of seats must be a whole number from 1 to 4.", "Liczba miejsc musi być liczbą całkowitą od 1 do 4.");
        field.focus();
        return;
      }
      title(t("Check your booking", "Sprawdź rezerwację"));
      surface.insertAdjacentHTML("beforeend", `<p>${t("Seats", "Liczba miejsc")} · ${seats}</p>
        <div class="actions"><button id="back">${t("Edit", "Zmień")}</button>
        <button id="book" class="primary">${t("Reserve", "Zarezerwuj")}</button></div>`);
      byId("back").onclick = () => { edit(); byId("seats").focus(); };
      byId("book").onclick = () => {
        title(t("Booking confirmed", "Potwierdzono rezerwację"));
        surface.insertAdjacentHTML("beforeend", `<p>${t("Seats", "Liczba miejsc")} · ${seats}</p>
          <button id="again">${t("Start again", "Zacznij od nowa")}</button>`);
        byId("again").onclick = () => { seats = ""; edit(); byId("seats").focus(); };
      };
    };
  }
  edit();
}

function reading() {
  surface.innerHTML = `<h2 id="heading">${t("A room for reading", "Pokój do czytania")}</h2>
    <article><p>${t("Before you move the shelves, sit where a reader will sit. Open a book. Look for a reflection on the page and a shadow where your hand rests.", "Zanim przesuniesz regały, usiądź na miejscu czytelnika. Otwórz książkę. Sprawdź, czy światło odbija się od strony i czy dłoń rzuca cień na tekst.")}</p>
    <p>${t("Move the lamp to the other side. Read the same paragraph again. Keep the lamp where the words are easiest to see.", "Przestaw lampę na drugą stronę. Przeczytaj ten sam akapit jeszcze raz. Zostaw lampę tam, gdzie najłatwiej odczytać słowa.")}</p></article>`;
}

function show() {
  const cases = [
    ["FLOW-04", t("Check the sum", "Sprawdź sumę"), t("Show open tasks. Add the two costs and compare the total.", "Pokaż otwarte zadania. Dodaj oba koszty i porównaj wynik z sumą."), t("12 + 25 = 37. A total of 77 includes the hidden row.", "12 + 25 = 37. Wynik 77 uwzględnia ukryty wiersz."), inventory],
    ["A-3.3.1 · A-3.3.3", t("Recover from a mistake", "Popraw błąd"), t("Leave the field empty and choose Review. Enter 2, choose Review again, then Reserve.", "Zostaw puste pole i wybierz „Sprawdź”. Wpisz 2, wybierz ponownie „Sprawdź”, a potem „Zarezerwuj”."), t("The message must name the field and tell you how to fix it. “Error” does neither.", "Komunikat ma wskazać pole i sposób poprawy. Sam „Błąd” nie daje żadnej z tych informacji."), booking],
    ["A-1.4.3", t("Measure contrast", "Zmierz kontrast"), t("Measure the paragraph against its background in both versions.", "Zmierz kontrast akapitu względem tła w obu wersjach."), t("These letters need at least 4.5:1. The pale version is about 2.3:1.", "Te litery wymagają co najmniej 4,5:1. Jasna wersja ma około 2,3:1."), reading]
  ];
  const [ref, test, task, answer, render] = cases[view];
  for (const [id, text] of Object.entries({ref, test, task, answer})) byId(id).textContent = text;
  [...byId("switcher").children].forEach((btn, i) => btn.setAttribute("aria-pressed", i === view));
  byId("mode").textContent = t("Introduce a fault", "Dodaj błąd");
  byId("hint").textContent = t("Expected result", "Oczekiwany wynik");
  surface.classList.toggle("broken", faulty());
  render();
}

function start() {
  document.documentElement.lang = t("en", "pl");
  byId("lang").lang = t("pl", "en");
  byId("lang").textContent = t("Polski", "English");
  byId("title").textContent = t("Spot the difference", "Znajdź różnicę");
  document.title = byId("title").textContent + " · T13 UI Standard";
  byId("intro").textContent = t("Try a task, introduce a fault and try again. Each switch resets the example. Nothing leaves this page.", "Wykonaj zadanie, wprowadź błąd i spróbuj ponownie. Po zmianie ustawień przykład zaczyna się od nowa. Dane pozostają na tej stronie.");
  const nav = byId("switcher");
  nav.setAttribute("aria-label", t("Examples", "Przykłady"));
  nav.replaceChildren();
  [t("Table", "Tabela"), t("Form", "Formularz"), t("Article", "Artykuł")].forEach((name, i) => {
    const btn = document.createElement("button");
    btn.textContent = name;
    btn.onclick = () => { view = i; byId("fault").checked = false; document.querySelector("details").open = false; show(); };
    nav.append(btn);
  });
  show();
}
byId("lang").onclick = () => { location.hash = t("pl", "en"); };
window.addEventListener("hashchange", () => { pl = location.hash === "#pl"; start(); });
byId("fault").onchange = show;
start();
