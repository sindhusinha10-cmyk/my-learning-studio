import fs from 'node:fs/promises';
import path from 'node:path';

export async function workshopRoot() {
  for (const base of [process.cwd(), path.dirname(process.cwd()), process.env.BOOK_WORKSHOP_REPO_ROOT].filter(Boolean) as string[]) {
    const candidate = path.join(base, 'work/design/book-builder-086');
    try { await fs.access(path.join(candidate, 'questions.json')); return candidate; } catch { /* Try next explicit root. */ }
  }
  throw new Error('Workshop assets missing. Set BOOK_WORKSHOP_REPO_ROOT to the repository root.');
}
export function statePath() {
  // Explicit override permits a durable directory outside build output.
  return process.env.BOOK_WORKSHOP_086_STATE || path.resolve(process.cwd(), '.book-workshop-private/086-decisions.json');
}
export async function readState() {
  try { return JSON.parse(await fs.readFile(statePath(), 'utf8')); }
  catch (error) { if ((error as NodeJS.ErrnoException).code === 'ENOENT') return {answers: {}, revision: 0, locked: false}; throw error; }
}
export const workshopHeaders = {'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'no-referrer'};
