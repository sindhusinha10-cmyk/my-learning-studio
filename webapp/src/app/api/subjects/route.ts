export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { SUBJECTS_DATA } from '@/lib/subjectData';

export async function GET() {
  const subjects = Object.values(SUBJECTS_DATA).map((s) => ({
    slug: s.slug,
    name: s.name,
    description: s.description,
    color: s.color,
    totalChapters: s.totalChapters,
    completedChapters: s.completedChapters,
    progress: s.progress,
    status: s.status,
    parts: s.parts,
  }));

  return NextResponse.json({ ok: true, subjects });
}
