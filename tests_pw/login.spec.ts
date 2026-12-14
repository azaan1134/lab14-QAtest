import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// Ажил 3: AI (Claude Opus 5.5)-ийн санал болгосон "self-healing" локатор.
// demo-v2.html-ийн DOM-оос: id алга болсон тул form доторх submit товчийг
// текстээр нь нарийсгаж барина (class .btn-primary нь загварын класс тул сонгоогүй).
test(`self-healing локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  const btn = page.locator('form button[type="submit"]:has-text("Нэвтрэх")');
  await expect(btn).toHaveCount(1);
  await btn.click();
});

// Ажил 3: семантик локатор — хэрэглэгчийн харж буйгаар (role + accessible name)
test(`семантик (semantic) локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
