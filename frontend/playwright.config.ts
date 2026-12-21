import { defineConfig, devices } from '@playwright/test'

const MOCK_PORT = 8765
const APP_PORT = 3210

// Runs the production build (`pnpm build` first) against e2e/mock-api.mjs, so
// what the browser renders is the CSS and JS that would ship — no backend needed.
export default defineConfig({
  testDir: 'e2e',
  outputDir: 'e2e/.results',
  use: {
    baseURL: `http://localhost:${APP_PORT}`,
    ...devices['Desktop Chrome'],
    viewport: { width: 1440, height: 900 },
    // Headless Chromium hides scrollbars by default; these tests look at them.
    launchOptions: { ignoreDefaultArgs: ['--hide-scrollbars'] },
  },
  webServer: [
    {
      command: 'node e2e/mock-api.mjs',
      port: MOCK_PORT,
      env: { MOCK_API_PORT: String(MOCK_PORT) },
      reuseExistingServer: !process.env.CI,
    },
    {
      command: 'node .output/server/index.mjs',
      port: APP_PORT,
      env: { PORT: String(APP_PORT), NUXT_PUBLIC_API_BASE: `http://localhost:${MOCK_PORT}` },
      reuseExistingServer: !process.env.CI,
    },
  ],
})
