// The pages work without this script.

const menu = document.getElementById("menu");
const wide = matchMedia("not all and (max-width: 960px)");

// Scrolls the menu, not the page, to the entry of this page.
function showCurrent() {
  const current = menu.querySelector("[aria-current]");
  if (current) menu.scrollTop = current.offsetTop - menu.clientHeight / 2;
}

// Closes the menu of a small screen.
function closeMenu() {
  if (menu.matches(":popover-open")) menu.hidePopover();
}

if ("popover" in HTMLElement.prototype) {
  menu.addEventListener("toggle", showCurrent);
  document.addEventListener("focusin", (event) => {
    if (!event.target.closest("#menu, [popovertarget]")) closeMenu();
  });
}
wide.addEventListener("change", () => {
  if ("popover" in HTMLElement.prototype) closeMenu();
  showCurrent();
});
showCurrent();

// Adds a link to each heading, for citing it. The heading keeps its own name.
for (const heading of document.querySelectorAll("main :is(h1, h2, h3, h4)[id]")) {
  const text = document.createElement("span");
  text.id = heading.id + "--text";
  text.append(...heading.childNodes);
  const link = document.createElement("a");
  link.className = "anchor";
  link.href = "#" + heading.id;
  link.textContent = "#";
  link.setAttribute("aria-label", "Link to this section");
  heading.append(text, link);
  heading.setAttribute("aria-labelledby", text.id);
}

// Lets the keyboard reach what scrolls sideways, and only that.
const scrollers = document.querySelectorAll(".table, .drawing, main pre");
function markScrollers() {
  for (const box of scrollers) {
    if (box.scrollWidth > box.clientWidth) box.tabIndex = 0;
    else box.removeAttribute("tabindex");
  }
}
markScrollers();
addEventListener("resize", markScrollers);
