import { NextResponse } from 'next/server';
import { resolveArtifact } from '@/lib/modern-history-artifact';

export const dynamic = 'force-dynamic';

const RESPONSE_HEADERS = {
  'Cache-Control': 'no-store, max-age=0',
  'X-Content-Type-Options': 'nosniff',
  'Referrer-Policy': 'no-referrer',
  'Cross-Origin-Resource-Policy': 'same-origin',
};

export async function GET(request: Request) {
  let params: URLSearchParams;
  try {
    params = new URL(request.url).searchParams;
  } catch {
    return NextResponse.json(
      {
        chapter: null,
        stage: null,
        artifact: null,
        path: null,
        sha256: null,
        bytes: null,
        parse_state: 'NOT_FOUND',
        error_code: 'BAD_REQUEST',
        content: null,
        truncated: false,
        error: 'Malformed request URL.',
      },
      { status: 400, headers: RESPONSE_HEADERS }
    );
  }

  const { status, payload } = resolveArtifact(params);
  return NextResponse.json(payload, { status, headers: RESPONSE_HEADERS });
}
