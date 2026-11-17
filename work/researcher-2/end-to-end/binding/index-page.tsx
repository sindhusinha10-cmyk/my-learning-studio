import Link from 'next/link';
import lessons from '@/lib/researcher2Lessons.json';
import './r2.css';

export default function ResearcherIndex() {
  return <article className="r2-lesson"><h1>Five sourced teaching POCs</h1>
    <p>Working lessons, not course-completion metrics. Open a topic, read its evidence boundaries, and attempt retrieval before revealing feedback.</p>
    <ul>{Object.entries(lessons).map(([slug, lesson]) => <li key={slug}>
      <Link href={`/researcher-2/${slug}`}>{lesson.title}</Link>
    </li>)}</ul>
    <p>Language is served here as language; the existing subject dashboard calls its English subject english.</p>
  </article>;
}
