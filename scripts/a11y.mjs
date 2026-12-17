import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright-core";
import axe from "axe-core";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../site");
const pages = ["/", "/es/", "/services/", "/visit/chat/book/", "/contact/payson/", "/cosmetic/", "/about/reviews/", "/es/nosotros/resenas/"];

function serve() {
  return new Promise((resolve) => {
    const server = createServer(async (req, res) => {
      let urlPath = decodeURIComponent((req.url || "/").split("?")[0]);
      if (urlPath.endsWith("/")) urlPath += "index.html";
      const file = path.join(root, urlPath);
      try {
        const data = await readFile(file);
        const type = file.endsWith(".css") ? "text/css" : file.endsWith(".js") ? "text/javascript" : "text/html";
        res.writeHead(200, { "content-type": type });
        res.end(data);
      } catch {
        res.writeHead(404);
        res.end("missing");
      }
    });
    server.listen(0, "127.0.0.1", () => resolve(server));
  });
}

const server = await serve();
const port = server.address().port;
const browser = await chromium.launch();
const failures = [];

try {
  const page = await browser.newPage();
  for (const route of pages) {
    await page.goto(`http://127.0.0.1:${port}${route}`, { waitUntil: "domcontentloaded" });
    await page.addScriptTag({ content: axe.source });
    const result = await page.evaluate(async () => {
      const outcome = await window.axe.run(document, {
        runOnly: { type: "tag", values: ["wcag2a", "wcag2aa"] },
      });
      return outcome.violations.map((item) => ({
        id: item.id,
        impact: item.impact,
        nodes: item.nodes.length,
        sample: item.nodes[0] && item.nodes[0].html.slice(0, 140),
      }));
    });
    const serious = result.filter((item) => item.impact === "serious" || item.impact === "critical");
    if (serious.length) failures.push({ route, serious });
  }

  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(`http://127.0.0.1:${port}/`, { waitUntil: "domcontentloaded" });
  await page.keyboard.press("Tab");
  const skip = await page.evaluate(() => document.activeElement && document.activeElement.className);
  if (!String(skip).includes("skip")) failures.push({ route: "keyboard", serious: [{ id: "skip-link", impact: "serious", nodes: 1, sample: String(skip) }] });
  await page.locator(".menu-toggle").focus();
  await page.keyboard.press("Enter");
  const open = await page.evaluate(() => document.getElementById("site-nav").classList.contains("open"));
  await page.keyboard.press("Escape");
  const inert = await page.evaluate(() => document.getElementById("site-nav").hasAttribute("inert"));
  if (!open) failures.push({ route: "keyboard", serious: [{ id: "menu-open", impact: "serious", nodes: 1, sample: "menu did not open" }] });
  if (!inert) failures.push({ route: "keyboard", serious: [{ id: "menu-inert", impact: "serious", nodes: 1, sample: "closed menu is focusable" }] });
} finally {
  await browser.close();
  server.close();
}

if (failures.length) {
  console.error(JSON.stringify(failures, null, 2));
  process.exit(1);
}
console.log("axe and keyboard smoke passed");
