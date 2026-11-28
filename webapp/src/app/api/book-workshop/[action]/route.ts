import fs from 'node:fs/promises';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {workshopRoot, workshopHeaders, readState, statePath} from '../../../../lib/book-workshop';
export const dynamic = 'force-dynamic';
export const runtime = 'nodejs';
type Context = {params: {action: string}};
type Answer = {choice: string; custom: string};
const json = (body: unknown, status = 200) => Response.json(body, {status, headers: workshopHeaders});
export async function GET(_: Request, {params}: Context) {
  try {
    if (['state', 'export'].includes(params.action)) return json(await readState());
    if (params.action === 'questions') return json(JSON.parse(await fs.readFile(path.join(await workshopRoot(), 'questions.json'), 'utf8')));
    if (params.action === 'example') return new Response(await fs.readFile(path.join(await workshopRoot(), 'EXAMPLE.md'), 'utf8'), {headers: {...workshopHeaders, 'Content-Type': 'text/plain; charset=utf-8'}});
    return json({error: 'Not found'}, 404);
  } catch { return json({error: 'Workshop storage/assets unavailable'}, 503); }
}
export async function POST(req: Request, {params}: Context) {
  if (!['save', 'lock'].includes(params.action)) return json({error: 'Not found'}, 404);
  if (req.headers.get('sec-fetch-site') === 'cross-site') return json({error: 'Cross-site write rejected'}, 403);
  if (!req.headers.get('content-type')?.startsWith('application/json')) return json({error: 'JSON required'}, 415);
  const file = statePath(), lock = file + '.write-lock';
  let handle: Awaited<ReturnType<typeof fs.open>> | undefined;
  try {
    const text = await req.text();
    if (Buffer.byteLength(text) > 400000) return json({error: 'Request too large'}, 413);
    const payload = JSON.parse(text);
    const questions: {id: string; options: string[]}[] = JSON.parse(await fs.readFile(path.join(await workshopRoot(), 'questions.json'), 'utf8'));
    const answers = payload.answers as Record<string, Answer>;
    if (!answers || typeof answers !== 'object' || Array.isArray(answers)) return json({error: 'Invalid answers'}, 400);
    for (const [id, value] of Object.entries(answers)) {
      const question = questions.find(q => q.id === id);
      if (!question || !value || typeof value.custom !== 'string' || value.custom.length > 12000 || !['', 'custom', ...question.options].includes(value.choice)) return json({error: 'Invalid answer'}, 400);
    }
    const model = JSON.parse(await fs.readFile(path.join(await workshopRoot(), 'model.json'), 'utf8'));
    if (payload.modelHash !== model.contentHash) return json({error: 'Artifact version changed or missing; reload'}, 409);
    const choice = answers['visual-choice']?.choice;
    const asset = model.alternatives.find((a: {id: string; hash: string}) => a.id === choice);
    if (answers['review-final']?.choice === 'Approve this assembled example version' && !(answers['review-skeleton']?.choice === 'Approve this example skeleton' && answers['review-placement']?.choice === 'Approve this example placement' && answers['review-text']?.choice === 'Approve this example text version' && asset && answers['review-svg']?.choice === 'Approve selected example SVG bundle' && answers['review-images']?.choice === 'Accept no raster images for this example')) return json({error: 'Example approval requires skeleton, placement, text, selected SVG review and no-image decision; production blocked'}, 400);
    const artifactBindings = {modelHash: model.contentHash, selectedAsset: asset ? choice : null, assetHash: asset?.hash || null, assembledHash: asset ? createHash('sha256').update(model.finals[choice!]).digest('hex') : null, scope: 'WORKSHOP_EXAMPLE_ONLY', productionAcceptance: 'BLOCKED'};
    await fs.mkdir(path.dirname(file), {recursive: true});
    try { handle = await fs.open(lock, 'wx'); }
    catch (error) { if ((error as NodeJS.ErrnoException).code === 'EEXIST') return json({error: 'Write in progress; retry. If process crashed, Chief must verify before removing stale lock.'}, 409); throw error; }
    const previous = await readState();
    if (previous.locked) return json({error: 'Responses locked; authorized revision required'}, 409);
    if (payload.revision !== previous.revision) return json({error: 'Stale revision; reload before editing'}, 409);
    const locking = params.action === 'lock';
    if (locking && !questions.every(q => answers[q.id]?.choice && (answers[q.id].choice !== 'custom' || answers[q.id].custom.trim()))) return json({error: 'Answer all questions first'}, 400);
    const state = {answers, artifactBindings, locked: locking, revision: previous.revision + 1, updated_at: new Date().toISOString(), status: locking ? 'OWNER_DECISIONS_LOCKED' : 'DRAFT', ...(locking ? {sha256: createHash('sha256').update(JSON.stringify(answers)).digest('hex')} : {})};
    const bytes = JSON.stringify(state, null, 2);
    await fs.writeFile(path.join(path.dirname(file), `revision-${state.revision}.json`), bytes, {flag: 'wx'});
    await fs.writeFile(file + '.tmp', bytes);
    await fs.rename(file + '.tmp', file);
    return json(state);
  } catch { return json({error: 'Invalid request or storage failure; no successful save claimed'}, 400); }
  finally { if (handle) { await handle.close(); await fs.unlink(lock).catch(() => {}); } }
}
