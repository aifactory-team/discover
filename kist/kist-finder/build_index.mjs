#!/usr/bin/env node
// KIST 전체 사이트 배치 크롤러 (build_index.mjs)
// 사용: node build_index.mjs [--limit N]
//
// 입력: data/meta/full_queue.json  (URL 목록)
// 출력:
//   data/raw/<slug>.html           각 페이지 HTML
//   data/raw/<slug>.meta.json      페이지 메타
//   data/meta/build_progress.log   진행 로그 (append)
//   data/meta/build_summary.json   완료 후 요약
//
// 정책:
//   - rate limit: 1.2초/요청
//   - 페이지 로드 대기: 3초 (KIST 사이트는 보통 빠름)
//   - 4xx/5xx: skip + 기록
//   - 이미 raw에 있는 slug는 skip (재실행 안전)

import { spawn } from 'node:child_process';
import { writeFile, readFile, mkdir, access } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { homedir } from 'node:os';
import path from 'node:path';

const DATA = path.join(homedir(), '.claude/skills/kist-finder/data');
const CLI  = path.join(homedir(), '.claude/skills/cheliped-browser/scripts/cheliped-cli.mjs');
const SESSION = 'kist-build';
const RATE_LIMIT_MS = 1000;
const PAGE_WAIT_MS  = 800;
const CLI_TIMEOUT_MS = 90000;

function urlToSlug(u) {
  const url = new URL(u);
  let slug = url.pathname.replace(/^\//, '').replace(/\//g, '_').replace(/\.do$/, '');
  if (url.search) {
    const params = [...url.searchParams.entries()]
      .map(([k, v]) => `${k}_${v}`).join('_');
    slug = `${slug}__${params}`;
  }
  return slug.replace(/[^a-zA-Z0-9가-힣_\-]/g, '_').slice(0, 120);
}

function log(msg) {
  const line = `[${new Date().toISOString()}] ${msg}`;
  console.log(line);
  return line;
}

async function appendLog(line) {
  await writeFile(path.join(DATA, 'meta/build_progress.log'), line + '\n', { flag: 'a' });
}

function runCli(commands) {
  return new Promise((resolve, reject) => {
    const child = spawn('node', [CLI, '--session', SESSION, JSON.stringify(commands)], {
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    let out = '', err = '';
    child.stdout.on('data', d => out += d.toString());
    child.stderr.on('data', d => err += d.toString());
    child.on('close', code => {
      if (code === 0) {
        try {
          // Strip trailing "Shell cwd was reset..." line if present
          const clean = out.replace(/\nShell cwd was reset.*$/s, '').trim();
          resolve(JSON.parse(clean));
        } catch (e) {
          reject(new Error(`Parse error: ${e.message}\nOutput: ${out.slice(0, 500)}`));
        }
      } else {
        reject(new Error(`CLI exit ${code}: ${err}`));
      }
    });
    setTimeout(() => { child.kill('SIGKILL'); reject(new Error('CLI timeout')); }, CLI_TIMEOUT_MS);
  });
}

async function fetchOne(url) {
  const slug = urlToSlug(url);
  const htmlPath = path.join(DATA, 'raw', `${slug}.html`);
  const metaPath = path.join(DATA, 'raw', `${slug}.meta.json`);
  if (existsSync(htmlPath) && existsSync(metaPath)) {
    return { slug, status: 'cached', url };
  }
  try {
    const result = await runCli([
      { cmd: 'goto', args: [url] },
      { cmd: 'run-js', args: [`({t:document.title,h:document.documentElement.outerHTML})`] },
    ]);
    const gotoR = result[0]?.result;
    const jsR = result[1]?.result?.result;
    if (!gotoR?.success || !jsR?.h) {
      return { slug, status: 'failed', url, error: `no html (goto=${JSON.stringify(gotoR)}, js=${JSON.stringify(jsR)?.slice(0,200)})` };
    }
    const html = jsR.h;
    const title = jsR.t || gotoR.title || '';
    // detect WAF/error pages
    if (title === 'Error' || /Request Blocked|400 Bad Request|404/i.test(title)) {
      return { slug, status: 'blocked', url, title };
    }
    await writeFile(htmlPath, html);
    await writeFile(metaPath, JSON.stringify({
      url, fetched_at: new Date().toISOString(),
      http_status: 200,
      content_hash: createHash('sha256').update(html).digest('hex'),
      title, bytes: html.length,
    }, null, 2));
    return { slug, status: 'fetched', url, title, bytes: html.length };
  } catch (e) {
    return { slug, status: 'error', url, error: e.message.slice(0, 200) };
  }
}

async function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

async function main() {
  const limit = parseInt(process.argv.find(a => a.startsWith('--limit='))?.split('=')[1]) || Infinity;
  const queueDoc = JSON.parse(await readFile(path.join(DATA, 'meta/full_queue.json'), 'utf8'));
  const urls = queueDoc.queue.slice(0, limit);
  await appendLog(log(`=== BUILD START === ${urls.length} URLs, limit=${limit}`));

  const counts = { fetched: 0, cached: 0, blocked: 0, failed: 0, error: 0 };
  const failures = [];

  for (let i = 0; i < urls.length; i++) {
    const url = urls[i];
    const r = await fetchOne(url);
    counts[r.status]++;
    if (['failed', 'blocked', 'error'].includes(r.status)) {
      failures.push(r);
    }
    if (i % 5 === 0 || i === urls.length - 1) {
      await appendLog(log(`[${i + 1}/${urls.length}] ${r.status.padEnd(8)} ${r.slug.slice(0, 50)} ${r.title || r.error || ''}`));
    }
    if (r.status !== 'cached') await sleep(RATE_LIMIT_MS);
  }

  // Close browser
  try { await runCli([{ cmd: 'close' }]); } catch (_) {}

  const summary = {
    completed_at: new Date().toISOString(),
    counts,
    total: urls.length,
    failures,
  };
  await writeFile(path.join(DATA, 'meta/build_summary.json'), JSON.stringify(summary, null, 2));
  await appendLog(log(`=== BUILD DONE === ${JSON.stringify(counts)}`));
}

main().catch(async (e) => {
  await appendLog(log(`FATAL: ${e.message}\n${e.stack}`));
  process.exit(1);
});
