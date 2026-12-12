export const dynamic = 'force-dynamic';
import { NextResponse, NextRequest } from 'next/server';
import { getSubjectChapters } from '@/lib/subjectData';

export async function GET(
  request: NextRequest,
  { params }: { params: Promise<{ subject: string }> }
) {
  const { subject } = await params;
  const slug = String(subject || '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');

  if (!slug) {
    return NextResponse.json(
      { ok: false, error: 'subject is required' },
      { status: 400 },
    );
  }

  const chapters = getSubjectChapters(slug);

  if (chapters.length === 0 && !['polity', 'history', 'economy', 'geography', 'language'].includes(slug)) {
    return NextResponse.json(
      { ok: false, error: `Subject '${slug}' not found` },
      { status: 404 },
    );
  }

  return NextResponse.json({ ok: true, subject: slug, chapters });
}
