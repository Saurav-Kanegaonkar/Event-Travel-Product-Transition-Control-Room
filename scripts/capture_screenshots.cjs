const fs = require("fs");
const path = require("path");
const { chromium } = require("../../CRM-Audience-Segmentation-QA-Console/node_modules/playwright");

const root = path.resolve(__dirname, "..");
const baseUrl = process.env.APP_URL || "http://localhost:4173";
const imageDir = path.join(root, "docs", "images");

const shots = [
  { view: "roadmap", file: "roadmap-prioritization.png" },
  { view: "transition", file: "transition-readiness.png" },
  { view: "prd", file: "prd-kpi-pack.png" },
];

async function capture(page, shot) {
  await page.click(`[data-view="${shot.view}"]`);
  await page.waitForTimeout(250);
  await page.screenshot({
    path: path.join(imageDir, shot.file),
    fullPage: true,
  });
}

(async () => {
  fs.mkdirSync(imageDir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 1040 } });
  await page.goto(baseUrl, { waitUntil: "networkidle" });

  for (const shot of shots) {
    await capture(page, shot);
  }

  await browser.close();
  console.log(`Captured ${shots.length} screenshots from ${baseUrl}.`);
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
