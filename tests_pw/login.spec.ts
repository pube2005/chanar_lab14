import { test } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

const pageUrl = (name: string) =>
  pathToFileURL(path.resolve(__dirname, '..', name)).href;

const DEMO = process.env.DEMO ?? 'demo-v1.html';

// Анхны ID локатор
test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// AI-ийн санал болгосон CSS локатор (B хувилбар)
test(`AI CSS локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('form.auth-form button[type="submit"]').click();
});

// AI-ийн сонгосон хамгийн тохиромжтой семантик локатор
test(`semantic локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
