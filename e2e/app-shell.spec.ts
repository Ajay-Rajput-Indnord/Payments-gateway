// Smoke coverage for the app shell: role-aware nav and a basic accessibility scan.
import { test, expect } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("support agent sees Raise Refund and Refund Detail, not the approver screens", async ({
  page,
}) => {
  await page.goto("/");
  const nav = page.getByRole("navigation", { name: "Primary" });
  await expect(nav.getByRole("link", { name: /raise refund/i })).toBeVisible();
  await expect(nav.getByRole("link", { name: /refund detail/i })).toBeVisible();
  await expect(nav.getByRole("link", { name: /pending refunds/i })).toHaveCount(
    0,
  );
  await expect(nav.getByRole("link", { name: /failed refunds/i })).toHaveCount(
    0,
  );
});

test("switching to finance approver swaps the visible nav items", async ({
  page,
}) => {
  await page.goto("/");
  const nav = page.getByRole("navigation", { name: "Primary" });
  await page.getByRole("button", { name: /support agent/i }).click();
  await page.getByRole("menuitem", { name: /finance approver/i }).click();

  await expect(
    nav.getByRole("link", { name: /pending refunds/i }),
  ).toBeVisible();
  await expect(
    nav.getByRole("link", { name: /failed refunds/i }),
  ).toBeVisible();
  await expect(nav.getByRole("link", { name: /raise refund/i })).toHaveCount(0);
});

test("navigating to each screen shows a title and no console errors", async ({
  page,
}) => {
  const errors: string[] = [];
  page.on("console", (msg) => {
    if (msg.type() === "error") errors.push(msg.text());
  });
  page.on("pageerror", (err) => errors.push(err.message));

  for (const path of [
    "/raise-refund",
    "/pending-refunds",
    "/failed-refunds",
    "/refunds",
    "/refunds/refund_123",
  ]) {
    await page.goto(path);
    await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  }

  expect(errors).toEqual([]);
});

test("home page has no automatically detectable accessibility violations", async ({
  page,
}) => {
  await page.goto("/");
  const results = await new AxeBuilder({ page }).analyze();
  expect(results.violations).toEqual([]);
});

const VIEWPORTS = [
  { name: "phone", width: 375, height: 667 },
  { name: "tablet", width: 768, height: 1024 },
  { name: "desktop", width: 1280, height: 800 },
];

for (const viewport of VIEWPORTS) {
  test(`no horizontal overflow at ${viewport.name} width`, async ({ page }) => {
    await page.setViewportSize(viewport);
    await page.goto("/");
    const hasOverflow = await page.evaluate(
      () =>
        document.documentElement.scrollWidth >
        document.documentElement.clientWidth,
    );
    expect(hasOverflow).toBe(false);
  });
}

test("mobile nav sheet opens from the Menu button at phone width", async ({
  page,
}) => {
  await page.setViewportSize({ width: 375, height: 667 });
  await page.goto("/");
  await expect(page.getByRole("navigation", { name: "Primary" })).toBeHidden();

  await page.getByRole("button", { name: /^menu$/i }).click();
  const sheetNav = page.getByRole("dialog").getByRole("navigation", {
    name: "Primary",
  });
  await expect(
    sheetNav.getByRole("link", { name: /raise refund/i }),
  ).toBeVisible();
});
