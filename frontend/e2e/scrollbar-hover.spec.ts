import { expect, test, type Locator, type Page } from '@playwright/test'

// The pills strip reserves room for a thin scrollbar under its content; this
// grabs just that band so hover/no-hover can be compared.
async function scrollbarBand(page: Page, strip: Locator) {
  const box = (await strip.boundingBox())!
  const band = await strip.evaluate((el) => el.offsetHeight - el.clientHeight)
  expect(band, 'strip should reserve room for a scrollbar').toBeGreaterThan(0)
  return page.screenshot({ clip: { x: box.x, y: box.y + box.height - band, width: box.width, height: band } })
}

// Pixels whose colour moved by more than a few levels: ignores antialiasing noise.
async function changedPixels(page: Page, a: Buffer, b: Buffer) {
  return page.evaluate(async ([a, b]) => {
    const load = async (b64: string) => {
      const img = new Image()
      img.src = `data:image/png;base64,${b64}`
      await img.decode()
      const c = new OffscreenCanvas(img.width, img.height).getContext('2d')!
      c.drawImage(img, 0, 0)
      return c.getImageData(0, 0, img.width, img.height).data
    }
    const [pa, pb] = await Promise.all([load(a), load(b)])
    let n = 0
    for (let i = 0; i < pa.length; i += 4) {
      if (Math.max(Math.abs(pa[i] - pb[i]), Math.abs(pa[i + 1] - pb[i + 1]), Math.abs(pa[i + 2] - pb[i + 2])) > 24) n++
    }
    return n
  }, [a.toString('base64'), b.toString('base64')])
}

test('namespace strip shows its scrollbar only while hovered', async ({ page }) => {
  await page.goto('/integrations')
  await page.getByText('acme', { exact: true }).click()

  const strip = page.locator('.scrollbar-hover').filter({ has: page.locator('.shrink-0') }).first()
  await strip.scrollIntoViewIfNeeded()
  expect(await strip.evaluate((el) => el.scrollWidth > el.clientWidth)).toBe(true)
  const shot = async (path: string) => page.screenshot({ path, clip: (await strip.locator('..').boundingBox())! })

  await page.mouse.move(5, 5)
  const idle = await scrollbarBand(page, strip)
  await shot('e2e/.results/scrollbar-idle.png')

  const box = (await strip.boundingBox())!
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2)
  await expect.poll(async () => changedPixels(page, idle, await scrollbarBand(page, strip)), {
    message: 'scrollbar should appear on hover',
  }).toBeGreaterThan(1_000_000)
  await shot('e2e/.results/scrollbar-hovered.png')

  await page.mouse.move(5, 5)
  await expect.poll(async () => changedPixels(page, idle, await scrollbarBand(page, strip)), {
    message: 'scrollbar should hide again',
  }).toBe(0)
})
