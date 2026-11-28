import fs from 'node:fs/promises';
import path from 'node:path';
import {workshopRoot, workshopHeaders} from '../../lib/book-workshop';
export const dynamic = 'force-dynamic';
export const runtime = 'nodejs';
export async function GET() {
  try {
    let html = await fs.readFile(path.join(await workshopRoot(), 'index.html'), 'utf8');
    html = html.replaceAll("'/api/", "'/api/book-workshop/").replaceAll("'/example'", "'/api/book-workshop/example'");
    return new Response(html, {headers: {...workshopHeaders, 'Content-Type': 'text/html; charset=utf-8'}});
  } catch {
    return new Response('Workshop assets unavailable. Chief must deploy work/design/book-builder-082 alongside this app.', {status: 503, headers: workshopHeaders});
  }
}
