import { spawnSync } from 'node:child_process';
const repo = (process.env.GITHUB_REPOSITORY || '').split('/')[1] || '';
const base = process.env.PAGES_BASE_PATH ?? (repo && !repo.endsWith('.github.io') ? '/' + repo : '');
if (base && (!base.startsWith('/') || base.endsWith('/'))) throw new Error('PAGES_BASE_PATH must start with / and have no trailing slash');
const result = spawnSync(process.execPath, ['node_modules/next/dist/bin/next', 'build', '--webpack'], { stdio: 'inherit', env: { ...process.env, ATIV_GITHUB_PAGES: '1', NEXT_PUBLIC_BASE_PATH: base } });
process.exit(result.status ?? 1);
