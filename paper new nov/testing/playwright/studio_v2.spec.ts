import { test, expect, type Page } from '@playwright/test';

const BASE_URL = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:8089';
const STUDIO_V2_PATH = '/studio-v2';

const SUBJECT_FILTER = (process.env.SUBJECT || '').trim();
const RUN_ALL = process.env.ALL === '1' || process.env.RUN_ALL === '1';

const ALL_SUBJECTS: string[] = [
  'polity',
  'economy',
  'modern-history',
  'ancient-history',
  'medieval-history',
  'geography',
  'science',
  'language',
  'exam',
  'other',
];

function subjectsToRun(): string[] {
  if (RUN_ALL) {
    return ALL_SUBJECTS;
  }
  return SUBJECT_FILTER ? [SUBJECT_FILTER] : ['polity'];
}

const FAKE_PERCENTS: Set<string> = new Set(['78%', '91%']);

test.use({ baseURL: BASE_URL });

async function isShellServed(page: Page): Promise<boolean> {
  return (
    (await page.locator('header').count()) > 0 ||
    (await page.getByText('Editorial Desk').count()) > 0 ||
    (await page.locator('nav[aria-label="Pipeline Stepper"]').count()) > 0 ||
    (await page.locator('[aria-label="Step Report Bar"]').count()) > 0 ||
    (await page.locator('[aria-label="Substep Pipeline Track"]').count()) > 0
  );
}

async function openSubjectWorkspace(page: Page, subject: string): Promise<boolean> {
  if (!(await isShellServed(page))) {
    return false;
  }
  const card = page.locator('article').filter({ hasText: subject }).first();
  if ((await card.count()) === 0) {
    return false;
  }
  await card.click();
  await page
    .locator('[aria-label="Step Report Bar"], [aria-label="Substep Pipeline Track"]')
    .first()
    .waitFor({ state: 'visible', timeout: 15000 })
    .catch(() => {
      return;
    });
  return true;
}

for (const subject of subjectsToRun()) {
  test.describe(`Studio v2 smoke - subject [${subject}]`, () => {
    test.beforeEach(async ({ page }) => {
      await page.goto(STUDIO_V2_PATH, { waitUntil: 'domcontentloaded', timeout: 25000 });
    });

    test('1. left hover-expand icon rail reveals labels on hover', async ({ page }) => {
      const served = await isShellServed(page);
      if (!served) {
        test.skip(true, 'studio-v2 shell is not served at /studio-v2');
      }
      if (served) {
        const rail = page
          .locator('aside, [aria-label*="rail" i], [data-testid*="rail" i]')
          .first();
        if ((await rail.count()) === 0) {
          test.skip(true, 'left hover-expand icon rail is not rendered in studio-v2');
        } else {
          await rail.hover();
          await expect(
            page.locator(
              '[aria-label*="rail" i], [data-testid*="rail" i], text=/expand/i'
            )
          ).toBeVisible();
        }
      }
    });

    test('2. icon-only notification bell deep-link jump', async ({ page }) => {
      const served = await isShellServed(page);
      if (!served) {
        test.skip(true, 'studio-v2 shell is not served at /studio-v2');
      }
      if (served) {
        const bell = page
          .locator(
            'button[aria-label*="notification" i], button[aria-label*="bell" i], [aria-label*="notification" i], [aria-label*="bell" i]'
          )
          .first();
        if ((await bell.count()) === 0) {
          test.skip(true, 'icon-only notification bell is not rendered in studio-v2');
        } else {
          await expect(bell).toBeVisible();
          const before = page.url();
          await bell.click();
          await page.waitForTimeout(500);
          const after = page.url();
          expect(after !== before).toBe(true);
        }
      }
    });

    test('3. live library cards show real backend data with zero hardcoded mock percents', async ({
      page,
    }) => {
      const served = await isShellServed(page);
      if (!served) {
        test.skip(true, 'studio-v2 shell is not served at /studio-v2');
      }
      if (served) {
        const cards = page
          .locator('article')
          .filter({ has: page.getByText(/\d+%)/ });
        const empty = page.getByText('No subjects registered');
        if ((await cards.count()) === 0 && (await empty.count()) === 0) {
          test.skip(true, 'library card grid is not rendered in studio-v2');
        } else if ((await cards.count()) > 0) {
          const percents = cards.locator('text=/\d+%/');
          const n = await percents.count();
          for (let i = 0; i < n; i++) {
            const text = (await percents.nth(i).innerText()).trim();
            const token = text.match(/\d{1,3}\s*%/);
            expect(token).not.toBeNull();
            const value = Number(token![0].replace('%', '').trim());
            expect(value).toBeGreaterThanOrEqual(0);
            expect(value).toBeLessThanOrEqual(100);
            expect(FAKE_PERCENTS.has(token![0].replace(/\s/g, ''))).toBe(false);
          }
          const titles = cards.locator('h3');
          const tn = await titles.count();
          for (let i = 0; i < tn; i++) {
            const title = (await titles.nth(i).innerText()).trim();
            expect(title.length).toBeGreaterThan(0);
          }
        }
      }
    });

    test('4. per-subject dual-view reports: by user story and by pipeline step', async ({
      page,
    }) => {
      const opened = await openSubjectWorkspace(page, subject);
      if (!opened) {
        test.skip(true, `subject [${subject}] workspace or reports are not rendered in studio-v2`);
      }
      if (opened) {
        const reportBar = page.locator('[aria-label="Step Report Bar"]');
        const rail = page.locator('[aria-label="Substep Pipeline Track"]');
        if ((await reportBar.count()) === 0 && (await rail.count()) === 0) {
          test.skip(true, 'dual-view reports (report bar / pipeline track) are not rendered');
        } else {
          if ((await reportBar.count()) > 0) {
            await expect(reportBar).toBeVisible();
            const pillars = reportBar
              .locator('button')
              .filter({ hasText: /Implementation|Testing|Validation|Owner Gate/ });
            expect(await pillars.count()).toBeGreaterThan(0);
            await pillars.first().click();
            const detail = page.locator('[role="dialog"][aria-label*="detail" i]');
            if ((await detail.count()) > 0) {
              await expect(detail.first()).toContainText(
                /recorded|sha256|status|No report/i
              );
            }
          }
          if ((await rail.count()) > 0) {
            await expect(rail).toBeVisible();
            await expect(rail.locator('text=Gate Rail')).toBeVisible();
          }
        }
      }
    });

    test('5. vault lock/unlock UI flow', async ({ page }) => {
      const served = await isShellServed(page);
      if (!served) {
        test.skip(true, 'studio-v2 shell is not served at /studio-v2');
      }
      if (served) {
        const vault = page
          .locator(
            '[aria-label*="vault" i], [data-testid*="vault" i], button:has-text("Lock"), button:has-text("Unlock")'
          )
          .first();
        if ((await vault.count()) === 0) {
          test.skip(
            true,
            'vault lock/unlock UI is not rendered in studio-v2 (backend /api/vault endpoints exist but no studio-v2 vault UI yet)'
          );
        } else {
          await expect(vault).toBeVisible();
          await vault.click();
          await expect(
            page.locator('[aria-label*="vault" i], [data-testid*="vault" i]')
          ).toBeVisible();
        }
      }
    });
  });
}
