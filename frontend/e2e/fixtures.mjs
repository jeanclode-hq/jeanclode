// Fictional data only: screenshots taken against it go into public PRs.
const now = '2026-01-01T00:00:00Z'
const ws = { id: 'ws-1', name: 'Acme', slug: 'acme', created_at: now, updated_at: now }

const orgNames = ['acme', 'core-services', 'payments-platform', 'search-relevance', 'infra-tools', 'mobile-apps', 'web-platform', 'data-pipelines', 'identity-access', 'observability']
const orgs = orgNames.map((name, i) => ({
  id: `org-${i}`,
  name,
  provider: 'gitlab',
  external_org_id: String(100 + i),
  base_url: 'https://gitlab.example.com',
  avatar_url: null,
  onboarding_step: 'done',
  repo_count: 12,
  created_at: now,
}))

const repos = Array.from({ length: 12 }, (_, i) => ({
  id: `repo-${i}`,
  org_id: 'org-0',
  root_org_id: 'org-0',
  name: `acme/service-${String.fromCharCode(97 + i)}`,
  external_id: String(1000 + i),
  provider: 'gitlab',
  web_url: `https://gitlab.example.com/acme/service-${String.fromCharCode(97 + i)}`,
  avatar_url: null,
  enabled: true,
  related: i % 3 === 0
    ? orgNames.slice(1, 9).map((o, j) => ({ id: `rel-${i}-${j}`, root_org_id: `org-${j + 1}`, name: `${o}/lib-${j}` }))
    : [],
}))

export const routes = [
  ['GET', /^\/config$/, { providers: { github_enabled: false, gitlab_enabled: true, llm_enabled: true, gitlab_instance_url: 'https://gitlab.example.com' }, setup_required: false, admin_enabled: true }],
  ['GET', /^\/auth\/me$/, { id: 'user-1', email: 'dev@example.com', created_at: now, display_username: 'dev', onboarding_step: 'done', last_workspace_id: ws.id, gitlab_username: 'dev' }],
  ['GET', /^\/workspaces$/, { workspaces: [ws] }],
  ['GET', /^\/organizations$/, orgs],
  ['GET', /^\/organizations\/[^/]+\/settings$/, { notify: { on_ready: [] }, related_repos: { always_include: [], pack_subgroup: true, excluded_subgroups: [] }, trigger_permission: 'anyone', network: { extra_hosts: [] } }],
  ['GET', /^\/organizations\/[^/]+\/subgroups$/, { items: [], max_pack_size: 30 }],
  ['GET', /^\/organizations\/[^/]+\/members$/, { members: [], total: 0 }],
  ['GET', /^\/repos$/, { items: repos, total: repos.length, enabled_count: repos.length, page: 1, has_more: false }],
]
