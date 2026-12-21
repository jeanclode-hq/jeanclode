import { createServer } from 'node:http'
import { routes } from './fixtures.mjs'

const port = Number(process.env.MOCK_API_PORT ?? 8765)

createServer((req, res) => {
  const url = new URL(req.url, 'http://x')
  const origin = req.headers.origin ?? '*'
  res.setHeader('Access-Control-Allow-Origin', origin)
  res.setHeader('Access-Control-Allow-Credentials', 'true')
  res.setHeader('Access-Control-Allow-Headers', req.headers['access-control-request-headers'] ?? '*')
  res.setHeader('Access-Control-Allow-Methods', 'GET,POST,PUT,PATCH,DELETE,OPTIONS')
  if (req.method === 'OPTIONS') return res.writeHead(204).end()

  const hit = routes.find(([method, re]) => method === req.method && re.test(url.pathname))
  if (!hit) {
    console.log(`MISS ${req.method} ${url.pathname}${url.search}`)
    return res.writeHead(404, { 'content-type': 'application/json' }).end('{"detail":"not mocked"}')
  }
  const body = typeof hit[2] === 'function' ? hit[2](url) : hit[2]
  res.writeHead(200, { 'content-type': 'application/json' }).end(JSON.stringify(body))
}).listen(port, () => console.log(`mock api on :${port}`))
