/* Turns the Mermaid diagrams of the built site into static SVG files.

   Run after Jekyll: node tools/diagrams/render.mjs <built site> <new folder>
   Copies the built site to the new folder. There, each block that Jekyll made from a Mermaid
   fence becomes a figure with an image, and the paragraph after it becomes the caption. The
   Markdown files and the built site stay as they are.

   Jekyll already finds the fences, so this step needs no Markdown parser. The images are files,
   so the pages need no script and no library to show them, and a label cannot change the page.

   The first line of a diagram names it: %% id: three-blocks. The image of that diagram on
   specifications/tcp-connection.html is assets/diagrams/specifications/tcp-connection/three-blocks.svg.
   tools/check_docs.py states the other rules for a diagram, and tools/check_site.py checks the result. */
import { cp, mkdir, readdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { renderMermaid } from "@mermaid-js/mermaid-cli";
import puppeteer from "puppeteer";

const BLOCK = /<pre><code class="language-mermaid">([\s\S]*?)<\/code><\/pre>(?:\s*<p>(<strong>Diagram\.<\/strong>[\s\S]*?)<\/p>)?/g;
const ID = /^%% id: ([a-z0-9]+(?:-[a-z0-9]+)*)\n/;
// Arial and Liberation Sans have the same widths, so a label that fits here fits for the reader.
const FONT = 'Arial, "Liberation Sans", Helvetica, sans-serif';
const ENTITIES = { "&lt;": "<", "&gt;": ">", "&quot;": '"', "&#39;": "'", "&amp;": "&" };

const unescape = (html) => html.replace(/&(?:lt|gt|quot|#39|amp);/g, (entity) => ENTITIES[entity]);
const escape = (text) => text.replace(/[&<>"]/g, (character) => `&#${character.charCodeAt(0)};`);

// The colours are those of the site.
async function configuration() {
  const css = await readFile(new URL("../../assets/site.css", import.meta.url), "utf8");
  const colour = (name) => css.match(new RegExp(`--${name}: (#[0-9A-Fa-f]{6});`))[1];
  const [ink, sky, blue, line, soft, text] = ["ink", "sky", "blue", "line", "soft", "text"].map(colour);
  return {
    securityLevel: "strict",
    theme: "base",
    look: "classic",
    htmlLabels: false,
    deterministicIds: true,
    fontFamily: FONT,
    fontSize: 15,
    // A white edge keeps a label readable where a vertical line crosses it.
    themeCSS: ".messageText, .loopText, .loopText > tspan { stroke: #ffffff !important; stroke-width: 5px; stroke-linejoin: round; paint-order: stroke; } .edgeLabel rect, .edgeLabel .label rect { opacity: 1 !important; fill: #ffffff !important; }",
    themeVariables: {
      fontFamily: FONT, fontSize: "15px", background: "#ffffff",
      primaryColor: soft, primaryBorderColor: blue, primaryTextColor: ink, textColor: text, lineColor: blue,
      secondaryColor: "#ffffff", tertiaryColor: "#ffffff", tertiaryBorderColor: line,
      actorBkg: ink, actorBorder: ink, actorTextColor: "#ffffff", actorLineColor: "#7c93a6",
      signalColor: blue, signalTextColor: ink, sequenceNumberColor: "#ffffff",
      noteBkgColor: soft, noteBorderColor: line, noteTextColor: text,
      labelBoxBkgColor: "#ffffff", labelBoxBorderColor: blue, labelTextColor: ink, loopTextColor: ink,
      edgeLabelBackground: "#ffffff", clusterBkg: "#ffffff", clusterBorder: line,
      activationBorderColor: sky,
    },
    sequence: { mirrorActors: false, useMaxWidth: false },
    flowchart: { useMaxWidth: false, htmlLabels: false, wrappingWidth: 320 },
    state: { useMaxWidth: false },
  };
}

// Without one of the two fonts, the labels would be measured with another one and could be cut.
async function requireFont(browser) {
  const page = await browser.newPage();
  const width = await page.evaluate(() => {
    const context = document.createElement("canvas").getContext("2d");
    context.font = '100px Arial, "Liberation Sans", monospace';
    return context.measureText("Gnutella2").width;
  });
  await page.close();
  if (Math.round(width) !== 428) throw new Error("Arial and Liberation Sans are missing: install the package fonts-liberation");
}

async function draw(browser, config, definition, name) {
  const { title, desc, data } = await renderMermaid(browser, definition, "svg", {
    mermaidConfig: config, backgroundColor: "transparent", fontEmbed: false, svgId: name,
  });
  if (!title || !desc) throw new Error("accTitle or accDescr is missing");
  const svg = new TextDecoder().decode(data);
  const [width, height] = svg.match(/viewBox="[^ "]+ [^ "]+ ([^ "]+) ([^ "]+)"/).slice(1).map((side) => Math.ceil(side));
  return { svg, width, height, alt: `${title}. ${desc}` };
}

export async function render(site, output) {
  await mkdir(output, { recursive: true });
  if ((await readdir(output)).length) throw new Error(`${output} is not empty`);
  await cp(site, output, { recursive: true });
  const pages = (await readdir(output, { recursive: true })).filter((file) => file.endsWith(".html")).sort();
  const config = await configuration();
  // Mermaid itself comes from the disk. A diagram cannot make the browser ask another host for anything.
  const browser = await puppeteer.launch({ headless: "shell", args: ["--host-resolver-rules=MAP * ~NOTFOUND"] });
  const failures = [];
  let count = 0;
  try {
    await requireFont(browser);
    for (const page of pages) {
      const file = path.join(output, page);
      const html = await readFile(file, "utf8");
      const figures = [];
      for (const [, code, caption] of html.matchAll(BLOCK)) {
        const definition = unescape(code);
        const id = definition.match(ID)?.[1];
        const fail = (reason) => failures.push(`${page}: ${id ?? "a diagram without an id"}: ${reason}`);
        if (!id) { fail("the first line is not %% id: followed by a name"); continue; }
        if (!caption) { fail("no caption follows, a paragraph that starts with **Diagram.**"); continue; }
        const image = path.join(output, "assets/diagrams", page.slice(0, -".html".length), `${id}.svg`);
        try {
          const { svg, width, height, alt } = await draw(browser, config, definition, `diagram-${id}`);
          await mkdir(path.dirname(image), { recursive: true });
          // wx: two diagrams with one name are an error.
          await writeFile(image, svg, { flag: "wx" });
          const source = path.relative(path.dirname(file), image).split(path.sep).join("/");
          figures.push(`<figure class="diagram">\n<div class="drawing" role="group" aria-label="Diagram"><img src="${source}" width="${width}" height="${height}" style="min-width: ${Math.round(width * 0.8)}px" alt="${escape(alt)}"></div>\n<figcaption>${caption}</figcaption>\n</figure>`);
          count += 1;
        } catch (error) {
          fail(error.message);
        }
      }
      if (figures.length && !failures.length) await writeFile(file, html.replace(BLOCK, () => figures.shift()));
    }
  } finally {
    await browser.close();
  }
  if (failures.length) throw new Error(`\n${failures.join("\n")}`);
  return count;
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [site, output] = process.argv.slice(2);
  if (!output) throw new Error("usage: node render.mjs <built site> <new folder>");
  console.log(`${await render(site, output)} diagrams drawn`);
}
