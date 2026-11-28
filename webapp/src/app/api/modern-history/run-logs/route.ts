import { NextRequest, NextResponse } from 'next/server';
import { getRunLogs } from '@/lib/modern-history-run-logs';

export const dynamic = 'force-dynamic';
export const revalidate = 0;
export const fetchCache = 'force-no-store';

const RESPONSE_HEADERS = {
  'Cache-Control': 'no-store, no-cache, must-revalidate, max-age=0',
  Pragma: 'no-cache',
  Expires: '0',
};

export async function GET(request: NextRequest) {
  const chaptersParam = request.nextUrl.searchParams.get('chapters');
  const chapters = chaptersParam
    ? chaptersParam.split(',').map((c) => c.trim()).filter(Boolean)
    : undefined;
  const payload = getRunLogs(chapters);
  return NextResponse.json(payload, { status: 200, headers: RESPONSE_HEADERS });
}
