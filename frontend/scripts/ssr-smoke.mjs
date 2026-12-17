// Boots the built Nitro server (.output) against a stub API and renders a few
// pages server-side. A successful `nuxt build` can still emit a server bundle
// that fails at runtime (an import that resolves only in the build tree), and
// the pod's readiness probe does not render anything.
import { spawn } from 'node:child_process'
import { createServer } from 'node:http'

const API_PORT = 8765
const PORT = 3765
const PAGES = ['/', '/login', '/integrations']
const MODULE_ERROR = /ERR_MODULE_NOT_FOUND|Cannot find module|Cannot find package/

const api = createServer((_req, res) => {
  res.setHeader('content-type', 'application/json')
  res.end('{}')
}).listen(API_PORT)

let logs = ''
const server = spawn(process.execPath, ['.output/server/index.mjs'], {
  env: {
    ...process.env,
    HOST: '127.0.0.1',
    PORT: String(PORT),
    NODE_ENV: 'production',
    NUXT_API_INTERNAL: `http://127.0.0.1:${API_PORT}`,
    NUXT_PUBLIC_API_BASE: `http://127.0.0.1:${API_PORT}`,
  },
})
server.stdout.on('data', (d) => {
  logs += d
})
server.stderr.on('data', (d) => {
  logs += d
})

async function waitForServer() {
  for (let i = 0; i < 60; i++) {
    try {
      await fetch(`http://127.0.0.1:${PORT}/`, { redirect: 'manual' })
      return
    } catch {
      await new Promise((r) => setTimeout(r, 500))
    }
  }
  throw new Error('SSR server did not start')
}

let failed = false
try {
  await waitForServer()
  for (const page of PAGES) {
    const res = await fetch(`http://127.0.0.1:${PORT}${page}`, { redirect: 'manual' })
    console.log(`${page} ${res.status}`)
    // The stub API answers `{}`, so data-driven pages may 500; the landing page must not.
    if (page === '/' && res.status >= 500)
      failed = true
  }
} catch (err) {
  console.error(err)
  failed = true
} finally {
  server.kill()
  api.close()
}

const moduleErrors = logs.split('\n').filter((line) => MODULE_ERROR.test(line))
if (moduleErrors.length) {
  console.error('Server bundle failed to resolve modules:\n' + [...new Set(moduleErrors)].join('\n'))
  failed = true
}
process.exit(failed ? 1 : 0)
