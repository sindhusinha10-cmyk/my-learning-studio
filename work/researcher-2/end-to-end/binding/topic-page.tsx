import { notFound } from 'next/navigation';
import Link from 'next/link';
import lessons from '@/lib/researcher2Lessons.json';
import '../r2.css';

export default function ResearcherTopic({ params }: { params: { subject: string } }) {
  const lesson = (lessons as Record<string, { title: string; html: string }>)[params.subject];
  if (!lesson) notFound();
  return <article className="r2-lesson"><Link href="/researcher-2">All five teaching POCs</Link>
    <h1>{lesson.title}</h1>
    {/* Only repository-authored, build-time HTML; never user or remote input. */}
    <div dangerouslySetInnerHTML={{ __html: lesson.html }} />
  </article>;
}
