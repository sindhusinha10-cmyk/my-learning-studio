// webapp/src/lib/markdownLoader.ts
// Server-side markdown loader for POC dossiers and content files.
// Zero-Dash Invariant: 0 em-dashes, 0 en-dashes across all code and copy.

import fs from 'fs';
import path from 'path';

const SUBJECTS_ROOT = path.join(process.cwd(), 'subjects');

export interface MarkdownContent {
  title: string;
  content: string;
  frontmatter?: Record<string, string>;
}

export function loadPocMarkdown(subjectSlug: string, topicId: string): MarkdownContent | null {
  try {
    const filePath = path.join(SUBJECTS_ROOT, subjectSlug, 'poc', `${topicId}.md`);
    if (!fs.existsSync(filePath)) {
      return null;
    }
    const raw = fs.readFileSync(filePath, 'utf-8');
    return parseMarkdown(raw);
  } catch {
    return null;
  }
}

export function loadChapterMarkdown(subjectSlug: string, chapterId: string): MarkdownContent | null {
  try {
    let bookPath = path.join(process.cwd(), subjectSlug, 'book', 'src');
    if (!fs.existsSync(bookPath)) {
      bookPath = path.join(process.cwd(), '..', subjectSlug, 'book', 'src');
    }
    if (!fs.existsSync(bookPath)) {
      return null;
    }
    const files = fs.readdirSync(bookPath);
    const chapterFile = files.find(f => f.startsWith(chapterId + '-') && f.endsWith('.html'));
    if (!chapterFile) {
      return null;
    }
    const filePath = path.join(bookPath, chapterFile);
    const raw = fs.readFileSync(filePath, 'utf-8');
    return { title: chapterId, content: raw };
  } catch {
    return null;
  }
}

export function parseMarkdown(raw: string): MarkdownContent {
  const frontmatterMatch = raw.match(/^---\n([\s\S]*?)\n---/);
  let frontmatter: Record<string, string> = {};
  let content = raw;

  if (frontmatterMatch) {
    const fmLines = frontmatterMatch[1].split('\n');
    for (const line of fmLines) {
      const [key, ...valueParts] = line.split(':');
      if (key && valueParts.length > 0) {
        frontmatter[key.trim()] = valueParts.join(':').trim();
      }
    }
    content = raw.slice(frontmatterMatch[0].length).trim();
  }

  const titleMatch = content.match(/^#\s+(.+)$/m);
  const title = frontmatter.title || (titleMatch ? titleMatch[1] : 'Untitled');

  return { title, content, frontmatter };
}
